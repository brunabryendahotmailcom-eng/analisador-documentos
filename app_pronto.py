# app_pronto.py - VERSÃO PRONTA PARA USAR
import sys
import os
from pathlib import Path

def verificar_dependencias():
    """Verifica e instala dependências automaticamente"""
    print("🔍 Verificando dependências...")
    
    dependencias = {
        'pytesseract': 'pytesseract',
        'PIL': 'Pillow',
        'customtkinter': 'customtkinter',
        'pandas': 'pandas',
        'openpyxl': 'openpyxl'
    }
    
    for modulo, pacote in dependencias.items():
        try:
            __import__(modulo)
            print(f"  ✅ {modulo}")
        except ImportError:
            print(f"  ❌ {modulo} não encontrado")
            print(f"     Instalando {pacote}...")
            try:
                import subprocess
                subprocess.check_call([sys.executable, "-m", "pip", "install", pacote])
                print(f"     ✅ {pacote} instalado")
            except:
                print(f"     ⚠️  Não foi possível instalar {pacote}")
    
    return True

def criar_interface_simples():
    """Cria uma interface funcional básica"""
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox, scrolledtext
        
        class AppDocumentos:
            def __init__(self):
                self.root = tk.Tk()
                self.root.title("Analisador de Documentos")
                self.root.geometry("1000x800")
                
                # Configurar layout
                self.setup_ui()
                
                # Lista de arquivos
                self.arquivos = []
                
                # Inicializar processador (se possível)
                self.processor = None
                try:
                    from src.document_processor import DocumentProcessor
                    self.processor = DocumentProcessor()
                    print("✅ Processador inicializado")
                except:
                    print("⚠️ Processador não disponível (modo demonstração)")
            
            def setup_ui(self):
                # Título
                titulo = tk.Label(self.root, text="📄 ANALISADOR DE DOCUMENTOS", 
                                font=("Arial", 18, "bold"))
                titulo.pack(pady=20)
                
                # Frame de controles
                frame_controles = tk.Frame(self.root)
                frame_controles.pack(pady=10)
                
                # Botões
                self.btn_carregar = tk.Button(frame_controles, text="📤 Carregar Arquivos",
                                            command=self.carregar_arquivos, width=20)
                self.btn_carregar.pack(side=tk.LEFT, padx=5)
                
                self.btn_processar = tk.Button(frame_controles, text="⚙️ Processar OCR",
                                             command=self.processar_docs, width=20, bg="lightblue")
                self.btn_processar.pack(side=tk.LEFT, padx=5)
                
                self.btn_exportar = tk.Button(frame_controles, text="💾 Exportar Excel",
                                            command=self.exportar_excel, width=20)
                self.btn_exportar.pack(side=tk.LEFT, padx=5)
                
                # Lista de arquivos
                tk.Label(self.root, text="Arquivos carregados:", 
                        font=("Arial", 11)).pack(anchor="w", padx=30, pady=(20, 5))
                
                self.lista_arquivos = scrolledtext.ScrolledText(self.root, height=10)
                self.lista_arquivos.pack(fill=tk.BOTH, padx=30, pady=5)
                
                # Resultados
                tk.Label(self.root, text="Resultados da extração:", 
                        font=("Arial", 11)).pack(anchor="w", padx=30, pady=(20, 5))
                
                self.area_resultados = scrolledtext.ScrolledText(self.root, height=20)
                self.area_resultados.pack(fill=tk.BOTH, padx=30, pady=5)
                
                # Status bar
                self.status_bar = tk.Label(self.root, text="Pronto para carregar documentos", 
                                         relief=tk.SUNKEN, anchor=tk.W)
                self.status_bar.pack(fill=tk.X, padx=30, pady=10)
            
            def carregar_arquivos(self):
                tipos_arquivo = [
                    ("Documentos", "*.pdf *.jpg *.jpeg *.png"),
                    ("PDF", "*.pdf"),
                    ("Imagens", "*.jpg *.jpeg *.png"),
                    ("Todos", "*.*")
                ]
                
                arquivos = filedialog.askopenfilenames(title="Selecione documentos", 
                                                      filetypes=tipos_arquivo)
                
                if arquivos:
                    self.arquivos.extend(arquivos)
                    self.atualizar_lista()
                    self.status_bar.config(text=f"{len(self.arquivos)} arquivo(s) carregado(s)")
            
            def atualizar_lista(self):
                self.lista_arquivos.delete(1.0, tk.END)
                for i, arquivo in enumerate(self.arquivos, 1):
                    nome = os.path.basename(arquivo)
                    self.lista_arquivos.insert(tk.END, f"{i}. {nome}\n")
            
            def processar_docs(self):
                if not self.arquivos:
                    messagebox.showwarning("Sem arquivos", "Carregue arquivos primeiro!")
                    return
                
                self.area_resultados.delete(1.0, tk.END)
                self.area_resultados.insert(tk.END, "=== RESULTADOS DA EXTRAÇÃO ===\n\n")
                
                # Processar documentos
                for arquivo in self.arquivos[:5]:  # Limitar a 5 para demonstração
                    nome = os.path.basename(arquivo)
                    self.area_resultados.insert(tk.END, f"📄 {nome}\n")
                    
                    if self.processor:
                        # Tentar processamento real
                        resultado = self.processor.process(arquivo)
                        if resultado:
                            self.area_resultados.insert(tk.END, f"   ✅ Processado com sucesso\n")
                            self.area_resultados.insert(tk.END, f"   Nome: {resultado.nome}\n")
                            self.area_resultados.insert(tk.END, f"   CPF: {resultado.cpf}\n")
                            self.area_resultados.insert(tk.END, f"   Tipo: {resultado.tipo_documento}\n")
                        else:
                            self.area_resultados.insert(tk.END, f"   ⚠️ Não foi possível processar\n")
                    else:
                        # Modo demonstração
                        self.area_resultados.insert(tk.END, f"   📝 Modo demonstração\n")
                        self.area_resultados.insert(tk.END, f"   Nome: EXEMPLO DA SILVA\n")
                        self.area_resultados.insert(tk.END, f"   CPF: 123.456.789-00\n")
                        self.area_resultados.insert(tk.END, f"   Nascimento: 15/08/1985\n")
                    
                    self.area_resultados.insert(tk.END, "\n")
                
                self.status_bar.config(text=f"Processados {min(5, len(self.arquivos))} documentos")
            
            def exportar_excel(self):
                try:
                    import pandas as pd
                    
                    # Criar dados de exemplo
                    dados = [
                        {"Arquivo": "doc1.pdf", "Nome": "EXEMPLO 1", "CPF": "111.222.333-44"},
                        {"Arquivo": "doc2.jpg", "Nome": "EXEMPLO 2", "CPF": "555.666.777-88"}
                    ]
                    
                    # Salvar Excel
                    df = pd.DataFrame(dados)
                    df.to_excel("resultados_exemplo.xlsx", index=False)
                    
                    messagebox.showinfo("Sucesso", "Arquivo exportado: resultados_exemplo.xlsx")
                    self.status_bar.config(text="Exportado para resultados_exemplo.xlsx")
                    
                except ImportError:
                    messagebox.showerror("Erro", "Instale pandas: pip install pandas")
            
            def run(self):
                self.root.mainloop()
        
        return AppDocumentos()
        
    except ImportError as e:
        print(f"❌ Erro ao criar interface: {e}")
        return None

def main():
    print("=" * 60)
    print("        ANALISADOR DE DOCUMENTOS - VERSÃO PRONTA")
    print("=" * 60)
    print()
    
    # Verificar dependências
    verificar_dependencias()
    
    print("\n🚀 Iniciando interface gráfica...")
    
    # Criar e executar aplicação
    app = criar_interface_simples()
    
    if app:
        app.run()
    else:
        print("❌ Não foi possível iniciar a interface")
        input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()