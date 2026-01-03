# install_safe.py - Instalação segura sem OpenCV
import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd):
    """Executa um comando e mostra resultado"""
    print(f"▶️  Executando: {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Sucesso")
            if result.stdout:
                print(f"   Saída: {result.stdout[:100]}...")
            return True
        else:
            print(f"❌ Erro (código {result.returncode})")
            if result.stderr:
                print(f"   Erro: {result.stderr[:200]}")
            return False
    except Exception as e:
        print(f"❌ Exceção: {e}")
        return False

def verificar_python():
    """Verifica se Python está acessível"""
    print("🔍 Verificando Python...")
    print(f"   Executável: {sys.executable}")
    print(f"   Versão: {sys.version}")
    return True

def main():
    print("=" * 60)
    print("    INSTALAÇÃO SEGURA - ANALISADOR DE DOCUMENTOS")
    print("=" * 60)
    
    # Verificar diretório atual
    current_dir = Path.cwd()
    print(f"📁 Diretório atual: {current_dir}")
    
    # Verificar Python
    verificar_python()
    
    # 1. Atualizar pip
    print("\n1. 📦 Atualizando pip...")
    run_command(f"{sys.executable} -m pip install --upgrade pip")
    
    # 2. Instalar dependências básicas (SEM OpenCV)
    print("\n2. 📦 Instalando dependências principais...")
    
    packages = [
        "pytesseract==0.3.10",
        "Pillow==10.1.0", 
        "pdf2image==1.16.3",
        "pandas==2.1.3",
        "openpyxl==3.1.2",
        "customtkinter==5.2.0",
        "pyyaml==6.0.1",
        "unidecode==1.3.7"
    ]
    
    for package in packages:
        run_command(f"pip install {package}")
    
    # 3. Verificar instalações
    print("\n3. 🔍 Verificando instalações...")
    
    test_imports = [
        ("pytesseract", "import pytesseract"),
        ("PIL/Pillow", "from PIL import Image"),
        ("pandas", "import pandas as pd"),
        ("customtkinter", "import customtkinter"),
        ("pdf2image", "from pdf2image import convert_from_path"),
        ("yaml", "import yaml")
    ]
    
    sucessos = 0
    for nome, import_cmd in test_imports:
        try:
            exec(import_cmd)
            print(f"  ✅ {nome}")
            sucessos += 1
        except ImportError as e:
            print(f"  ❌ {nome}: {e}")
    
    print(f"\n📊 Resultado: {sucessos}/{len(test_imports)} dependências OK")
    
    # 4. Verificar Tesseract
    print("\n4. 🔍 Verificando Tesseract OCR...")
    try:
        import pytesseract
        # Tentar encontrar Tesseract
        possiveis_caminhos = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
        ]
        
        encontrado = False
        for caminho in possiveis_caminhos:
            if os.path.exists(caminho):
                print(f"  ✅ Tesseract encontrado em: {caminho}")
                encontrado = True
                break
        
        if not encontrado:
            print("  ⚠️ Tesseract não encontrado automaticamente")
            print("  📝 Baixe em: https://github.com/UB-Mannheim/tesseract/wiki")
            print("  📝 Instale em: C:\\Program Files\\Tesseract-OCR")
            
    except Exception as e:
        print(f"  ❌ Erro ao verificar Tesseract: {e}")
    
    # 5. Criar config.yaml se não existir
    print("\n5. ⚙️ Verificando configuração...")
    config_path = current_dir / "config.yaml"
    if not config_path.exists():
        print("  📝 Criando config.yaml...")
        config_content = """# Configuração do Analisador de Documentos
app:
  name: "Analisador de Documentos"
  version: "1.0.0"

ocr:
  tesseract_path: ""  # Preencher com: C:\\Program Files\\Tesseract-OCR\\tesseract.exe
  languages: ["por", "eng"]

paths:
  input: "./data/input"
  output: "./data/output"
  temp: "./data/temp"

export:
  default_format: "excel"
"""
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                f.write(config_content)
            print("  ✅ config.yaml criado")
        except Exception as e:
            print(f"  ❌ Erro ao criar config.yaml: {e}")
    else:
        print("  ✅ config.yaml já existe")
    
    print("\n" + "=" * 60)
    print("🎉 INSTALAÇÃO CONCLUÍDA!")
    
    if sucessos >= 5:  # Pelo menos 5/7 dependências
        print("\n✅ Sistema pronto para uso!")
        print("✅ Execute: python app_final.py")
    else:
        print("\n⚠️  Algumas dependências podem estar faltando")
        print("📝 Execute novamente ou instale manualmente:")
        print("   pip install pytesseract Pillow pandas customtkinter")
    
    print("\n📋 Próximos passos:")
    print("1. Verifique se o Tesseract está instalado")
    print("2. Configure o caminho em config.yaml se necessário")
    print("3. Coloque documentos em data/input/")
    print("4. Execute: python app_final.py")
    
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()