# build_exe.py
"""
Script para criar executável .exe do Analisador de Documentos
"""
import os
import sys
import shutil
import subprocess
from pathlib import Path
from PyInstaller import __main__ as pyi_main

def clean_build_folders():
    """Limpa pastas de build anteriores"""
    folders = ['build', 'dist', '__pycache__']
    for folder in folders:
        if os.path.exists(folder):
            print(f"Limpando {folder}...")
            shutil.rmtree(folder)
    
    # Remover arquivos .spec
    for spec in Path('.').glob('*.spec'):
        spec.unlink()

def create_exe():
    """Cria o executável usando PyInstaller"""
    print("🔨 Construindo executável...")
    
    # Configurações do PyInstaller
    args = [
        'main_gui.py',  # Arquivo principal
        '--name=AnalisadorDocumentos',
        '--windowed',  # Sem console
        '--onefile',   # Um único arquivo .exe
        '--icon=assets/icon.ico',  # Se tiver ícone
        '--add-data=config.yaml;.',
        '--add-data=templates;templates',
        '--add-data=data;data',
        '--hidden-import=customtkinter',
        '--hidden-import=pytesseract',
        '--hidden-import=cv2',
        '--hidden-import=PIL',
        '--hidden-import=pandas',
        '--hidden-import=openpyxl',
        '--hidden-import=yaml',
        '--collect-all=customtkinter',
        '--collect-all=pytesseract',
        '--clean',
        '--noconfirm'
    ]
    
    try:
        # Use the imported PyInstaller __main__ alias
        pyi_main.run(args)
        print("✅ Executável criado com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao criar executável: {e}")
        return False
    
    return True

def create_installer():
    """Cria instalador Inno Setup (opcional)"""
    print("\n📦 Criando instalador...")
    
    # Script Inno Setup (salvar como setup.iss)
    iss_content = '''[Setup]
AppName=Analisador de Documentos
AppVersion=1.0.0
DefaultDirName={pf}\\AnalisadorDocumentos
DefaultGroupName=Analisador Documentos
OutputDir=installer
OutputBaseFilename=AnalisadorDocumentos_Setup
Compression=lzma2
SolidCompression=yes
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "dist\\AnalisadorDocumentos.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "templates\\*"; DestDir: "{app}\\templates"; Flags: recursesubdirs
Source: "data\\*"; DestDir: "{app}\\data"; Flags: recursesubdirs
Source: "config.yaml"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\\Analisador de Documentos"; Filename: "{app}\\AnalisadorDocumentos.exe"
Name: "{commondesktop}\\Analisador de Documentos"; Filename: "{app}\\AnalisadorDocumentos.exe"

[Run]
Filename: "{app}\\AnalisadorDocumentos.exe"; Description: "Executar aplicação"; Flags: postinstall nowait skipifsilent
'''
    
    with open('setup.iss', 'w', encoding='utf-8') as f:
        f.write(iss_content)
    
    print("✅ Script de instalação criado: setup.iss")
    print("\n📝 Para compilar o instalador:")
    print("1. Baixe Inno Setup: https://jrsoftware.org/isdl.php")
    print("2. Abra setup.iss no Inno Setup Compiler")
    print("3. Clique em Compile")

def create_bat_launcher():
    """Cria um launcher .bat mais simples"""
    print("\n🎯 Criando launcher automático...")
    
    bat_content = '''@echo off
chcp 65001 > nul
title Analisador de Documentos
echo ========================================
echo    ANALISADOR DE DOCUMENTOS - v1.0
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado!
    echo.
    echo 📦 Instalando dependências automaticamente...
    
    REM Tentar instalar Python automaticamente
    echo 1. Baixe Python em: https://www.python.org/downloads/
    echo 2. MARQUE a opção "Add Python to PATH"
    echo 3. Reexecute este programa
    echo.
    pause
    exit /b 1
)

REM Verificar se está no ambiente virtual
if not exist "venv" (
    echo ⚙️ Configurando ambiente...
    python -m venv venv
    call venv\\Scripts\\activate.bat
    pip install -r requirements.txt
) else (
    call venv\\Scripts\\activate.bat
)

REM Verificar Tesseract
echo 🔍 Verificando Tesseract OCR...
where tesseract >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Tesseract não encontrado!
    echo.
    echo 📥 Instale o Tesseract OCR:
    echo 1. Baixe em: https://github.com/UB-Mannheim/tesseract/wiki
    echo 2. Instale em: C:\\Program Files\\Tesseract-OCR
    echo 3. O programa tentará encontrar automaticamente
    echo.
)

REM Iniciar aplicação
echo.
echo 🚀 Iniciando Analisador de Documentos...
echo.
python main_gui.py

pause
'''
    
    with open('Start_Analisador.bat', 'w', encoding='utf-8') as f:
        f.write(bat_content)
    
    print("✅ Launcher criado: Start_Analisador.bat")
    print("   Execute este arquivo para iniciar o programa")

def check_dependencies():
    """Verifica e instala dependências"""
    print("🔍 Verificando dependências...")
    
    # Verificar PyInstaller
    try:
        import PyInstaller
        print("✅ PyInstaller encontrado")
    except ImportError:
        print("📦 Instalando PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    # Verificar outras dependências
    try:
        import customtkinter
        print("✅ CustomTkinter encontrado")
    except ImportError:
        print("📦 Instalando CustomTkinter...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "customtkinter"])
    
    return True

def main():
    """Menu principal de build"""
    print("=" * 50)
    print("CONSTRUTOR DE EXECUTÁVEL")
    print("=" * 50)
    
    print("\nSelecione a opção:")
    print("1. Criar executável .exe (Recomendado)")
    print("2. Criar launcher .bat (Sem instalação)")
    print("3. Criar instalador completo")
    print("4. Sair")
    
    choice = input("\nOpção: ").strip()
    
    if choice == "1":
        clean_build_folders()
        check_dependencies()
        if create_exe():
            print("\n🎉 Executável criado em: dist\\AnalisadorDocumentos.exe")
            print("\n📌 Para distribuir:")
            print("   • Copie a pasta 'dist' inteira")
            print("   • Inclua também 'templates' e 'data'")
    
    elif choice == "2":
        create_bat_launcher()
        print("\n🎯 Para usar:")
        print("   • Execute 'Start_Analisador.bat'")
        print("   • Compartilhe toda a pasta do projeto")
    
    elif choice == "3":
        clean_build_folders()
        check_dependencies()
        create_exe()
        create_installer()
    
    elif choice == "4":
        print("Até logo!")
        return
    
    else:
        print("Opção inválida!")
    
    print("\nPressione Enter para sair...")
    input()

if __name__ == "__main__":
    main()