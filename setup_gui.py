# setup_gui.py
"""
Script para configurar e instalar dependências da interface
"""
import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Instala as dependências"""
    print("📦 Instalando dependências...")
    
    requirements = [
        "customtkinter>=5.2.0",
        "Pillow>=10.1.0",
        "pytesseract>=0.3.10",
        "opencv-python-headless>=4.8.1.78",
        "pdf2image>=1.16.3",
        "pandas>=2.1.3",
        "openpyxl>=3.1.2",
        "pyyaml>=6.0.1"
    ]
    
    for package in requirements:
        print(f"  Instalando {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"  ✅ {package} instalado")
        except subprocess.CalledProcessError:
            print(f"  ❌ Falha ao instalar {package}")
    
    print("\n✅ Todas dependências instaladas!")

def check_tesseract():
    """Verifica se Tesseract está instalado"""
    print("\n🔍 Verificando Tesseract OCR...")
    
    try:
        import pytesseract
        # Tentar encontrar tesseract
        pytesseract.get_tesseract_version()
        print("✅ Tesseract encontrado!")
        return True
    except:
        print("❌ Tesseract não encontrado")
        print("\n📥 Por favor, instale o Tesseract:")
        print("1. Baixe em: https://github.com/UB-Mannheim/tesseract/wiki")
        print("2. Instale na pasta padrão (C:\\Program Files\\Tesseract-OCR)")
        print("3. Ou configure o caminho em config.yaml")
        return False

def create_desktop_shortcut():
    """Cria atalho na área de trabalho (Windows)"""
    if sys.platform == "win32":
        print("\n📝 Criando atalho na área de trabalho...")
        
        desktop = Path.home() / "Desktop"
        shortcut_path = desktop / "Analisador de Documentos.lnk"
        
        # Criar arquivo .bat para iniciar
        bat_content = f'''@echo off
cd /d "{Path(__file__).parent}"
python main_gui.py
pause
'''
        
        bat_path = Path(__file__).parent / "start_app.bat"
        with open(bat_path, "w") as f:
            f.write(bat_content)
        
        print(f"✅ Execute: {bat_path}")
        print("✅ Ou use: python main_gui.py")

def main():
    """Configuração completa"""
    print("=" * 50)
    print("CONFIGURADOR - ANALISADOR DE DOCUMENTOS")
    print("=" * 50)
    
    # Instalar dependências
    install = input("\nInstalar dependências? (s/n): ").lower()
    if install == 's':
        install_requirements()
    
    # Verificar Tesseract
    check_tesseract()
    
    # Criar atalho
    if sys.platform == "win32":
        create = input("\nCriar atalho? (s/n): ").lower()
        if create == 's':
            create_desktop_shortcut()
    
    print("\n" + "=" * 50)
    print("🎉 Configuração concluída!")
    print("\nComo usar:")
    print("1. Interface gráfica: python main_gui.py")
    print("2. Linha de comando: python main.py caminho/arquivo.pdf")
    print("3. Com atalho: Execute start_app.bat")
    print("\nPressione Enter para sair...")
    input()

if __name__ == "__main__":
    main()