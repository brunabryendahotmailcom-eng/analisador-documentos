# src/gui/main_window.py
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import threading
import os
from pathlib import Path
from typing import List, Optional
import queue

from src.document_processor import DocumentProcessor
from src.exporters.excel_exporter import ExcelExporter
from src.models.document_data import DocumentData
from src.utils.logger import logger

class MainWindow:
    """Janela principal da aplicação"""
    
    def __init__(self):
        # Configuração do tema
        ctk.set_appearance_mode("dark")  # dark, light, system
        ctk.set_default_color_theme("blue")  # blue, green, dark-blue
        
        # Criar janela principal
        self.window = ctk.CTk()
        self.window.title("Analisador de Documentos - v1.0")
        self.window.geometry("1200x700")
        self.window.minsize(1000, 600)
        
        # Inicializar componentes
        self.processor = DocumentProcessor()
        self.exporter = ExcelExporter()
        self.current_documents: List[DocumentData] = []
        
        # Fila para comunicação entre threads
        self.result_queue = queue.Queue()
        
        # Configurar layout
        self._setup_ui()
        
        # Verificar mensagens da fila periodicamente
        self.window.after(100, self._check_queue)
        
        # Centralizar janela
        self._center_window()
    
    def _center_window(self):
        """Centraliza a janela na tela"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')
    
    def _setup_ui(self):
        """Configura todos os componentes da interface"""
        # Configurar grid (4x3)
        self.window.grid_rowconfigure(0, weight=1)
        self.window.grid_columnconfigure(1, weight=1)
        self.window.grid_columnconfigure(2, weight=2)
        
        # ===== SIDEBAR ESQUERDA =====
        sidebar = ctk.CTkFrame(self.window, width=200, corner_radius=0)
        sidebar.grid(row=0, column=0, rowspan=4, sticky="nsew")
        sidebar.grid_propagate(False)
        
        # Logo/Título
        title_label = ctk.CTkLabel(
            sidebar, 
            text="📄 DocAnalyzer",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.pack(pady=(30, 20))
        
        # Botões de ação
        btn_style = {"height": 40, "font": ctk.CTkFont(size=14)}
        
        self.btn_upload = ctk.CTkButton(
            sidebar,
            text="📤 Upload Arquivo",
            command=self.upload_file,
            **btn_style
        )
        self.btn_upload.pack(pady=10, padx=20, fill="x")
        
        self.btn_upload_folder = ctk.CTkButton(
            sidebar,
            text="📁 Upload Pasta",
            command=self.upload_folder,
            **btn_style
        )
        self.btn_upload_folder.pack(pady=10, padx=20, fill="x")
        
        self.btn_process = ctk.CTkButton(
            sidebar,
            text="⚙️ Processar",
            command=self.process_documents,
            state="disabled",
            **btn_style
        )
        self.btn_process.pack(pady=10, padx=20, fill="x")
        
        self.btn_export = ctk.CTkButton(
            sidebar,
            text="💾 Exportar Excel",
            command=self.export_to_excel,
            state="disabled",
            **btn_style
        )
        self.btn_export.pack(pady=10, padx=20, fill="x")
        
        self.btn_clear = ctk.CTkButton(
            sidebar,
            text="🗑️ Limpar Tudo",
            command=self.clear_all,
            fg_color="transparent",
            border_width=2,
            text_color=("gray10", "#DCE4EE"),
            **btn_style
        )
        self.btn_clear.pack(pady=10, padx=20, fill="x")
        
        # Configurações
        settings_label = ctk.CTkLabel(
            sidebar, 
            text="Configurações",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        settings_label.pack(pady=(30, 10))
        
        # Modo de tema
        self.theme_var = ctk.StringVar(value="dark")
        theme_menu = ctk.CTkOptionMenu(
            sidebar,
            values=["dark", "light", "system"],
            command=self.change_theme,
            variable=self.theme_var
        )
        theme_menu.pack(pady=5, padx=20, fill="x")
        
        # Informações
        info_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        info_frame.pack(side="bottom", fill="x", pady=20)
        
        version_label = ctk.CTkLabel(
            info_frame, 
            text="v1.0.0",
            font=ctk.CTkFont(size=12)
        )
        version_label.pack()
        
        # ===== ÁREA CENTRAL =====
        # Frame principal
        main_frame = ctk.CTkFrame(self.window, corner_radius=10)
        main_frame.grid(row=0, column=1, columnspan=2, padx=20, pady=20, sticky="nsew")
        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Título central
        self.title_label = ctk.CTkLabel(
            main_frame,
            text="📤 Arraste ou clique para fazer upload",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.title_label.pack(pady=20)
        
        # Área de upload (com drag and drop)
        self.upload_frame = ctk.CTkFrame(main_frame, height=300, corner_radius=15)
        self.upload_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Ícone de upload
        upload_icon = ctk.CTkLabel(
            self.upload_frame,
            text="📄",
            font=ctk.CTkFont(size=50)
        )
        upload_icon.pack(pady=(50, 10))
        
        self.upload_label = ctk.CTkLabel(
            self.upload_frame,
            text="Arraste arquivos aqui ou clique para procurar",
            font=ctk.CTkFont(size=14)
        )
        self.upload_label.pack(pady=10)
        
        self.file_info_label = ctk.CTkLabel(
            self.upload_frame,
            text="Formatos suportados: PDF, JPG, PNG, BMP, TIFF",
            text_color="gray",
            font=ctk.CTkFont(size=12)
        )
        self.file_info_label.pack(pady=5)
        
        # Lista de arquivos
        self.file_list_frame = ctk.CTkScrollableFrame(main_frame, height=150)
        self.file_list_frame.pack(fill="x", padx=20, pady=10)
        self.file_list_frame.pack_forget()  # Esconder inicialmente
        
        # Progresso
        self.progress_bar = ctk.CTkProgressBar(main_frame, height=20)
        self.progress_bar.pack(pady=10, padx=20, fill="x")
        self.progress_bar.set(0)
        self.progress_bar.pack_forget()
        
        self.progress_label = ctk.CTkLabel(
            main_frame,
            text="",
            font=ctk.CTkFont(size=12)
        )
        self.progress_label.pack()
        self.progress_label.pack_forget()
        
        # ===== ÁREA DE RESULTADOS =====
        results_frame = ctk.CTkFrame(self.window, corner_radius=10)
        results_frame.grid(row=1, column=1, columnspan=2, padx=20, pady=(0, 20), sticky="nsew")
        results_frame.grid_rowconfigure(0, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)
        
        # Tabela de resultados (usando Treeview)
        self._setup_results_table(results_frame)
        
        # Configurar eventos de drag and drop
        self._setup_drag_drop()
    
    def _setup_results_table(self, parent_frame):
        """Configura a tabela de resultados"""
        # Cabeçalho
        header = ctk.CTkFrame(parent_frame)
        header.pack(fill="x", padx=10, pady=10)
        
        results_title = ctk.CTkLabel(
            header,
            text="📋 Resultados da Extração",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        results_title.pack(side="left")
        
        # Contador
        self.results_count = ctk.CTkLabel(
            header,
            text="0 documentos",
            font=ctk.CTkFont(size=12)
        )
        self.results_count.pack(side="right", padx=10)
        
        # Frame da tabela
        table_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        table_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Colunas
        columns = [
            "Arquivo", "Tipo", "Nome", "CPF", "Nascimento", 
            "RG", "Órgão", "Confiança"
        ]
        
        # Criar Treeview com scrollbars
        from tkinter import ttk
        
        # Scrollbar vertical
        vsb = ttk.Scrollbar(table_frame, orient="vertical")
        vsb.pack(side='right', fill='y')
        
        # Scrollbar horizontal
        hsb = ttk.Scrollbar(table_frame, orient="horizontal")
        hsb.pack(side='bottom', fill='x')
        
        # Treeview
        self.results_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set,
            height=8
        )
        
        # Configurar scrollbars
        vsb.config(command=self.results_tree.yview)
        hsb.config(command=self.results_tree.xview)
        
        # Configurar colunas
        column_widths = [150, 80, 200, 120, 100, 100, 80, 70]
        for col, width in zip(columns, column_widths):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, minwidth=50)
        
        # Pack treeview
        self.results_tree.pack(fill="both", expand=True)
        
        # Configurar estilo
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", 
                       background="#2b2b2b",
                       foreground="white",
                       fieldbackground="#2b2b2b",
                       rowheight=25)
        style.configure("Treeview.Heading",
                       background="#3b3b3b",
                       foreground="white",
                       relief="flat")
        style.map("Treeview", background=[("selected", "#1f6aa5")])
    
    def _setup_drag_drop(self):
        """Configura eventos de drag and drop"""
        # Para funcionar, precisamos de mais configurações
        # Por enquanto, vamos usar apenas o clique
        self.upload_frame.bind("<Button-1>", lambda e: self.upload_file())
    
    def upload_file(self):
        """Abre diálogo para selecionar arquivo"""
        file_types = [
            ("Todos os formatos", "*.pdf *.jpg *.jpeg *.png *.bmp *.tiff *.tif"),
            ("PDF", "*.pdf"),
            ("Imagens", "*.jpg *.jpeg *.png"),
            ("TIFF/BMP", "*.tiff *.tif *.bmp")
        ]
        
        files = filedialog.askopenfilenames(
            title="Selecione os documentos",
            filetypes=file_types
        )
        
        if files:
            self._add_files(list(files))
    
    def upload_folder(self):
        """Abre diálogo para selecionar pasta"""
        folder = filedialog.askdirectory(title="Selecione uma pasta")
        
        if folder:
            # Buscar todos arquivos suportados na pasta
            supported = ['.pdf', '.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
            all_files = []
            
            for ext in supported:
                all_files.extend(Path(folder).glob(f"*{ext}"))
                all_files.extend(Path(folder).glob(f"*{ext.upper()}"))
            
            if all_files:
                self._add_files([str(f) for f in all_files])
            else:
                messagebox.showwarning("Pasta vazia", 
                    "Nenhum arquivo suportado encontrado na pasta.")
    
    def _add_files(self, file_paths: List[str]):
        """Adiciona arquivos à lista"""
        if not hasattr(self, 'selected_files'):
            self.selected_files = []
        
        # Filtrar duplicados
        new_files = [f for f in file_paths if f not in self.selected_files]
        
        if new_files:
            self.selected_files.extend(new_files)
            self._update_file_list()
            
            # Habilitar botão de processar
            self.btn_process.configure(state="normal")
            
            # Atualizar label
            self.upload_label.configure(
                text=f"{len(self.selected_files)} arquivo(s) selecionado(s)"
            )
    
    def _update_file_list(self):
        """Atualiza a lista de arquivos na interface"""
        # Limpar lista anterior
        for widget in self.file_list_frame.winfo_children():
            widget.destroy()
        
        if not self.selected_files:
            self.file_list_frame.pack_forget()
            return
        
        # Mostrar frame da lista
        self.file_list_frame.pack(fill="x", padx=20, pady=10)
        
        # Adicionar cada arquivo
        for i, file_path in enumerate(self.selected_files):
            file_frame = ctk.CTkFrame(self.file_list_frame, height=40)
            file_frame.pack(fill="x", pady=2)
            
            # Ícone baseado na extensão
            ext = Path(file_path).suffix.lower()
            if ext == '.pdf':
                icon = "📕"
            elif ext in ['.jpg', '.jpeg', '.png']:
                icon = "🖼️"
            else:
                icon = "📄"
            
            # Nome do arquivo (curto)
            file_name = Path(file_path).name
            if len(file_name) > 30:
                file_name = file_name[:27] + "..."
            
            # Label com nome
            label = ctk.CTkLabel(
                file_frame,
                text=f"{icon} {file_name}",
                anchor="w",
                font=ctk.CTkFont(size=12)
            )
            label.pack(side="left", padx=10)
            
            # Botão de remover
            remove_btn = ctk.CTkButton(
                file_frame,
                text="✕",
                width=30,
                height=30,
                font=ctk.CTkFont(size=12),
                command=lambda f=file_path: self._remove_file(f)
            )
            remove_btn.pack(side="right", padx=10)
    
    def _remove_file(self, file_path: str):
        """Remove arquivo da lista"""
        if hasattr(self, 'selected_files'):
            self.selected_files = [f for f in self.selected_files if f != file_path]
            self._update_file_list()
            
            if not self.selected_files:
                self.btn_process.configure(state="disabled")
                self.upload_label.configure(
                    text="Arraste arquivos aqui ou clique para procurar"
                )
    
    def process_documents(self):
        """Processa todos os documentos selecionados"""
        if not hasattr(self, 'selected_files') or not self.selected_files:
            return
        
        # Limpar resultados anteriores
        self.current_documents = []
        self._clear_results_table()
        
        # Mostrar progresso
        self.progress_bar.pack(pady=10, padx=20, fill="x")
        self.progress_label.pack()
        self.progress_bar.set(0)
        
        # Desabilitar botões durante processamento
        self._set_buttons_state("disabled")
        
        # Processar em thread separada
        thread = threading.Thread(
            target=self._process_in_thread,
            args=(self.selected_files,),
            daemon=True
        )
        thread.start()
    
    def _process_in_thread(self, files: List[str]):
        """Processa documentos em thread separada"""
        try:
            total_files = len(files)
            
            for i, file_path in enumerate(files, 1):
                # Atualizar progresso
                progress = i / total_files
                self.result_queue.put(("progress", progress, f"Processando {i}/{total_files}"))
                
                # Processar documento
                logger.info(f"Processando: {file_path}")
                result = self.processor.process(file_path)
                
                if result:
                    self.result_queue.put(("result", result))
                else:
                    self.result_queue.put(("error", f"Falha ao processar: {Path(file_path).name}"))
            
            # Processamento concluído
            self.result_queue.put(("complete", len(self.current_documents)))
            
        except Exception as e:
            logger.error(f"Erro no processamento: {e}")
            self.result_queue.put(("error", f"Erro: {str(e)}"))
    
    def _check_queue(self):
        """Verifica mensagens na fila (chamado periodicamente)"""
        try:
            while True:
                msg_type, *args = self.result_queue.get_nowait()
                
                if msg_type == "progress":
                    progress, message = args
                    self.progress_bar.set(progress)
                    self.progress_label.configure(text=message)
                
                elif msg_type == "result":
                    document = args[0]
                    self.current_documents.append(document)
                    self._add_to_results_table(document)
                
                elif msg_type == "error":
                    error_msg = args[0]
                    self.progress_label.configure(text=error_msg, text_color="red")
                
                elif msg_type == "complete":
                    count = args[0]
                    self.progress_label.configure(
                        text=f"✅ Processamento concluído! {count} documentos extraídos.",
                        text_color="green"
                    )
                    self.progress_bar.set(1)
                    
                    # Habilitar botões
                    self._set_buttons_state("normal")
                    
                    # Habilitar exportação se houver resultados
                    if self.current_documents:
                        self.btn_export.configure(state="normal")
                    
                    # Atualizar contador
                    self.results_count.configure(text=f"{count} documento(s)")
                    
        except queue.Empty:
            pass
        
        # Continuar verificando
        self.window.after(100, self._check_queue)
    
    def _add_to_results_table(self, document: DocumentData):
        """Adiciona resultado à tabela"""
        values = [
            Path(document.arquivo_origem).name,
            document.tipo_documento,
            document.nome,
            document.cpf,
            document.data_nascimento,
            document.rg_numero,
            document.rg_orgao,
            f"{document.confianca:.1f}%"
        ]
        
        # Inserir na treeview
        self.results_tree.insert("", "end", values=values)
    
    def _clear_results_table(self):
        """Limpa a tabela de resultados"""
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        self.results_count.configure(text="0 documentos")
    
    def _set_buttons_state(self, state: str):
        """Define estado dos botões (normal/disabled)"""
        buttons = [self.btn_upload, self.btn_upload_folder, 
                  self.btn_process, self.btn_clear]
        
        for btn in buttons:
            btn.configure(state=state)
    
    def export_to_excel(self):
        """Exporta resultados para Excel"""
        if not self.current_documents:
            messagebox.showwarning("Sem dados", 
                "Nenhum dado para exportar. Processe documentos primeiro.")
            return
        
        # Diálogo para salvar
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile="documentos_extraidos.xlsx"
        )
        
        if file_path:
            try:
                self.exporter.export(self.current_documents, file_path)
                messagebox.showinfo("Sucesso", 
                    f"Dados exportados para:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao exportar: {str(e)}")
    
    def clear_all(self):
        """Limpa todos os dados"""
        if hasattr(self, 'selected_files'):
            self.selected_files = []
            self._update_file_list()
        
        self.current_documents = []
        self._clear_results_table()
        
        # Resetar interface
        self.btn_process.configure(state="disabled")
        self.btn_export.configure(state="disabled")
        self.upload_label.configure(
            text="Arraste arquivos aqui ou clique para procurar"
        )
        
        # Esconder progresso
        self.progress_bar.pack_forget()
        self.progress_label.pack_forget()
        
        messagebox.showinfo("Limpeza", "Todos os dados foram limpos.")
    
    def change_theme(self, new_theme: str):
        """Altera o tema da interface"""
        ctk.set_appearance_mode(new_theme)
    
    def run(self):
        """Inicia a aplicação"""
        self.window.mainloop()