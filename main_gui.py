# main_gui.py - VERSÃO FINAL FUNCIONAL
import sys
import os
from pathlib import Path

def setup_environment():
    """Configura o ambiente Python"""
    # Adicionar diretórios ao PATH
    current_dir = Path(__file__).parent
    sys.path.insert(0, str(current_dir))
    
    # Verificar dependências
    try:
        import customtkinter
        print("✅ CustomTkinter OK")
    except ImportError:
        print("❌ CustomTkinter não instalado")
        print("   Execute: pip install customtkinter")
        return False
    
    try:
        import pytesseract
        print("✅ Pytesseract OK")
    except ImportError:
        print("❌ Pytesseract não instalado")
        print("   Execute: pip install pytesseract")
        return False
    
    try:
        from PIL import Image
        print("✅ PIL/Pillow OK")
    except ImportError:
        print("❌ PIL não instalado")
        print("   Execute: pip install pillow")
        return False
    
    return True

def main():
    print("=" * 50)
    print("   ANALISADOR DE DOCUMENTOS - v1.0")
    print("=" * 50)
    print()
    
    # Configurar ambiente
    if not setup_environment():
        input("\nPressione Enter para sair...")
        return
    
    # Tentar importar a interface
    try:
        print("📦 Carregando interface gráfica...")
        
        # Importar depois de verificar dependências
        from src.gui.main_window import MainWindow
        
        print("✅ Interface carregada com sucesso!")
        print("🚀 Iniciando aplicação...")
        print()
        
        # Iniciar aplicação
        app = MainWindow()
        app.run()
        
    except ImportError as e:
        print(f"❌ ERRO DE IMPORTAÇÃO: {e}")
        print("\n📋 Verificando estrutura...")
        
        # Listar conteúdo de src
        src_path = Path(__file__).parent / "src"
        if src_path.exists():
            print(f"\n📁 Conteúdo de {src_path}:")
            for item in src_path.iterdir():
                if item.is_dir():
                    print(f"  📂 {item.name}/")
                    for subitem in item.iterdir():
                        print(f"    📄 {subitem.name}")
                else:
                    print(f"  📄 {item.name}")
        
    except Exception as e:
        print(f"❌ ERRO INESPERADO: {e}")
        import traceback
        traceback.print_exc()
    
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()