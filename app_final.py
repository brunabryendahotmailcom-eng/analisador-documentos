# app_final.py - VERSÃO COMPLETA QUE USA TODOS OS MÓDULOS
import sys
import os
from pathlib import Path
import traceback

# ============================================================================
# 1. CONFIGURAÇÃO DO AMBIENTE
# ============================================================================

def configurar_ambiente():
    """Configura o ambiente Python com todos os caminhos necessários"""
    print("⚙️ Configurando ambiente...")
    
    # Adicionar diretórios ao PATH
    diretorio_atual = Path(__file__).parent
    sys.path.insert(0, str(diretorio_atual))
    
    # Criar pastas necessárias se não existirem
    pastas_necessarias = ['data/input', 'data/output', 'templates']
    for pasta in pastas_necessarias:
        caminho = diretorio_atual / pasta
        caminho.mkdir(parents=True, exist_ok=True)
    
    return diretorio_atual

def verificar_e_instalar_dependencias():
    """Verifica e instala automaticamente dependências faltantes"""
    print("📦 Verificando dependências...")
    
    dependencias = [
        ('pytesseract', 'pytesseract'),
        ('PIL', 'Pillow'),
        ('customtkinter', 'customtkinter'),
        ('pandas', 'pandas'),
        ('openpyxl', 'openpyxl'),
        ('pdf2image', 'pdf2image'),
        ('pyyaml', 'PyYAML')
    ]
    
    faltando = []
    
    for modulo, pacote in dependencias:
        try:
            __import__(modulo)
            print(f"  ✅ {modulo}")
        except ImportError:
            print(f"  ❌ {modulo} (pacote: {pacote})")
            faltando.append(pacote)
    
    if faltando:
        print(f"\n📥 Instalando {len(faltando)} dependência(s)...")
        try:
            import subprocess
            for pacote in faltando:
                print(f"  Instalando {pacote}...")
                subprocess.check_call([sys.executable, "-m", "pip", "install", pacote])
                print(f"  ✅ {pacote} instalado")
        except Exception as e:
            print(f"  ⚠️ Não foi possível instalar automaticamente: {e}")
            print(f"\n📝 Instale manualmente:")
            print(f"  pip install {' '.join(faltando)}")
    
    return True

# ============================================================================
# 2. IMPORTAÇÃO DOS MÓDULOS DO SEU PROJETO
# ============================================================================

def importar_modulos_projeto():
    """Importa todos os módulos do seu projeto"""
    print("\n📁 Importando módulos do projeto...")
    
    modulos = {
        'logger': 'src.utils.logger',
        'DocumentData': 'src.models.document_data',
        'ExcelExporter': 'src.exporters.excel_exporter',
        'OCREngine': 'src.ocr_engine',
        'DocumentProcessor': 'src.document_processor',
        'MainWindow': 'src.gui.main_window'
    }
    
    importados = {}
    falhas = []
    
    for nome, caminho in modulos.items():
        try:
            if '.' in caminho:
                # Importação com pontos (módulo.classe)
                partes = caminho.split('.')
                modulo = __import__(partes[0])
                
                for parte in partes[1:]:
                    modulo = getattr(modulo, parte)
                
                importados[nome] = modulo
            else:
                # Importação direta
                importados[nome] = __import__(caminho)
            
            print(f"  ✅ {nome}")
            
        except ImportError as e:
            print(f"  ❌ {nome}: {str(e)}")
            falhas.append(f"{nome} ({caminho})")
        except Exception as e:
            print(f"  ⚠️ {nome}: Erro inesperado - {str(e)}")
            falhas.append(f"{nome} ({caminho})")
    
    if falhas:
        print(f"\n⚠️  {len(falhas)} módulo(s) com problemas:")
        for falha in falhas:
            print(f"  • {falha}")
    
    return importados

# ============================================================================
# 3. INTERFACE GRÁFICA UNIFICADA
# ============================================================================

def criar_interface_unificada(modulos_importados):
    """Cria a interface gráfica usando todos os módulos importados"""
    
    # Verificar se temos o mínimo necessário
    if 'MainWindow' not in modulos_importados:
        print("❌ Não foi possível importar MainWindow")
        return criar_interface_fallback()
    
    print("\n🚀 Iniciando interface principal...")
    try:
        # Usar a MainWindow do seu projeto
        MainWindow = modulos_importados['MainWindow']
        app = MainWindow()
        return app
    except Exception as e:
        print(f"❌ Erro ao criar MainWindow: {e}")
        traceback.print_exc()
        return criar_interface_fallback()

def criar_interface_fallback():
    """Interface alternativa se a principal falhar"""
    print("🔄 Criando interface alternativa...")
    
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox, scrolledtext
        
        class InterfaceFallback:
            def __init__(self):
                self.root = tk.Tk()
                self.root.title("Analisador de Documentos [Modo Alternativo]")
                self.root.geometry("900x700")
                
                self.arquivos = []
                self.setup_interface()
            
            def setup_interface(self):
                # Título
                tk.Label(self.root, text="📄 ANALISADOR DE DOCUMENTOS", 
                        font=("Arial", 16, "bold")).pack(pady=20)
                
                # Botões principais
                frame_botoes = tk.Frame(self.root)
                frame_botoes.pack(pady=10)
                
                tk.Button(frame_botoes, text="📤 Carregar Documentos", 
                         command=self.carregar_documentos, width=25).pack(side=tk.LEFT, padx=5)
                
                tk.Button(frame_botoes, text="⚙️ Testar OCR", 
                         command=self.testar_ocr, width=25, bg="lightblue").pack(side=tk.LEFT, padx=5)
                
                # Lista de arquivos
                tk.Label(self.root, text="Documentos carregados:", 
                        font=("Arial", 11)).pack(anchor="w", padx=30, pady=(20, 5))
                
                self.texto_arquivos = scrolledtext.ScrolledText(self.root, height=8)
                self.texto_arquivos.pack(fill=tk.BOTH, padx=30, pady=5)
                
                # Logs/Resultados
                tk.Label(self.root, text="Logs do sistema:", 
                        font=("Arial", 11)).pack(anchor="w", padx=30, pady=(20, 5))
                
                self.texto_logs = scrolledtext.ScrolledText(self.root, height=15)
                self.texto_logs.pack(fill=tk.BOTH, padx=30, pady=5)
                
                # Status
                self.status = tk.Label(self.root, text="Sistema inicializado", 
                                      relief=tk.SUNKEN, anchor=tk.W)
                self.status.pack(fill=tk.X, padx=30, pady=10)
                
                # Adicionar logs iniciais
                self.adicionar_log("Sistema inicializado com sucesso")
                self.adicionar_log(f"Python: {sys.version}")
            
            def carregar_documentos(self):
                arquivos = filedialog.askopenfilenames(
                    filetypes=[
                        ("Documentos", "*.pdf *.jpg *.png *.jpeg"),
                        ("PDF", "*.pdf"),
                        ("Imagens", "*.jpg *.png *.jpeg")
                    ]
                )
                
                if arquivos:
                    self.arquivos.extend(arquivos)
                    self.atualizar_lista_arquivos()
                    self.adicionar_log(f"Carregados {len(arquivos)} documento(s)")
            
            def atualizar_lista_arquivos(self):
                self.texto_arquivos.delete(1.0, tk.END)
                for i, arquivo in enumerate(self.arquivos, 1):
                    nome = os.path.basename(arquivo)
                    self.texto_arquivos.insert(tk.END, f"{i}. {nome}\n")
            
            def testar_ocr(self):
                if not self.arquivos:
                    messagebox.showwarning("Aviso", "Carregue documentos primeiro!")
                    return
                
                self.adicionar_log("Iniciando teste OCR...")
                
                # Tentar usar o OCREngine do seu projeto
                try:
                    # Importar diretamente (fallback)
                    from src.ocr_engine import OCREngine
                    ocr = OCREngine()
                    
                    arquivo_teste = self.arquivos[0]
                    self.adicionar_log(f"Testando OCR em: {os.path.basename(arquivo_teste)}")
                    
                    # Testar extração
                    texto = ocr.extract_text(arquivo_teste)
                    
                    if texto:
                        self.adicionar_log(f"✅ OCR funcionando! Extraídos {len(texto)} caracteres")
                        self.adicionar_log(f"Prévia: {texto[:100]}...")
                    else:
                        self.adicionar_log("⚠️ OCR não extraiu texto")
                        
                except Exception as e:
                    self.adicionar_log(f"❌ Erro no OCR: {str(e)}")
            
            def adicionar_log(self, mensagem):
                from datetime import datetime
                timestamp = datetime.now().strftime("%H:%M:%S")
                self.texto_logs.insert(tk.END, f"[{timestamp}] {mensagem}\n")
                self.texto_logs.see(tk.END)
                self.status.config(text=mensagem)
            
            def executar(self):
                self.root.mainloop()
        
        return InterfaceFallback()
        
    except Exception as e:
        print(f"❌ Falha crítica: Não foi possível criar interface: {e}")
        return None

# ============================================================================
# 4. FUNÇÃO PRINCIPAL
# ============================================================================

def main():
    """Função principal do sistema"""
    print("=" * 60)
    print("       ANALISADOR DE DOCUMENTOS - SISTEMA COMPLETO")
    print("=" * 60)
    print()
    
    try:
        # 1. Configurar ambiente
        configurar_ambiente()
        
        # 2. Verificar dependências
        verificar_e_instalar_dependencias()
        
        # 3. Importar módulos do projeto
        modulos = importar_modulos_projeto()
        
        # 4. Criar e executar interface
        print("\n" + "=" * 60)
        
        app = criar_interface_unificada(modulos)
        
        if app:
            if hasattr(app, 'run'):
                app.run()
            elif hasattr(app, 'executar'):
                app.executar()
            elif hasattr(app, 'mainloop'):
                app.mainloop()
            else:
                print("❌ Interface não possui método de execução conhecido")
        else:
            print("❌ Não foi possível criar interface")
        
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ ERRO CRÍTICO: {e}")
        traceback.print_exc()
        input("\nPressione Enter para sair...")

# ============================================================================
# 5. EXECUÇÃO
# ============================================================================

if __name__ == "__main__":
    main()