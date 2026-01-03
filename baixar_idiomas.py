# baixar_idiomas.py
import os
from pathlib import Path

try:
    import requests
except ImportError as e:
    print("❌ Módulo 'requests' não encontrado. Instale com: pip install requests")
    print(f"Detalhes: {e}")
    exit(1)

def baixar_idioma_tesseract():
    """Baixa arquivos de idioma para Tesseract"""
    print("🌍 Baixando arquivos de idioma para Tesseract...")
    
    # Pasta onde o Tesseract está instalado
    tesseract_path = Path(r"C:\Program Files\Tesseract-OCR")
    
    if not tesseract_path.exists():
        print(f"❌ Tesseract não encontrado em: {tesseract_path}")
        # Tentar encontrar
        possiveis = [
            r"C:\Program Files\Tesseract-OCR",
            r"C:\Program Files (x86)\Tesseract-OCR"
        ]
        for caminho in possiveis:
            if Path(caminho).exists():
                tesseract_path = Path(caminho)
                print(f"✅ Encontrado em: {tesseract_path}")
                break
    
    # Pasta tessdata
    tessdata_path = tesseract_path / "tessdata"
    tessdata_path.mkdir(exist_ok=True)
    
    print(f"📁 Pasta tessdata: {tessdata_path}")
    
    # URLs dos arquivos de idioma
    idiomas = {
        "por": "https://github.com/tesseract-ocr/tessdata/raw/main/por.traineddata",
        "eng": "https://github.com/tesseract-ocr/tessdata/raw/main/eng.traineddata",
        "por_vert": "https://github.com/tesseract-ocr/tessdata/raw/main/por_vert.traineddata",
        "osd": "https://github.com/tesseract-ocr/tessdata/raw/main/osd.traineddata"
    }
    
    for codigo, url in idiomas.items():
        arquivo_destino = tessdata_path / f"{codigo}.traineddata"
        
        if arquivo_destino.exists():
            print(f"✅ {codigo}.traineddata já existe")
            continue
        
        print(f"📥 Baixando {codigo}.traineddata...")
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            with open(arquivo_destino, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print(f"✅ {codigo}.traineddata baixado com sucesso")
            
        except Exception as e:
            print(f"❌ Erro ao baixar {codigo}: {e}")
            print(f"📝 Baixe manualmente de: {url}")
    
    # Verificar arquivos baixados
    print(f"\n🔍 Verificando arquivos em {tessdata_path}:")
    arquivos = list(tessdata_path.glob("*.traineddata"))
    
    if arquivos:
        for arquivo in arquivos:
            tamanho_mb = arquivo.stat().st_size / (1024 * 1024)
            print(f"  📄 {arquivo.name} ({tamanho_mb:.1f} MB)")
    else:
        print("  ⚠️ Nenhum arquivo .traineddata encontrado")
    
    # Criar variável de ambiente TESSDATA_PREFIX
    print(f"\n⚙️ Configurando variável de ambiente...")
    os.environ['TESSDATA_PREFIX'] = str(tessdata_path)
    
    print(f"\n✅ Configuração concluída!")
    print(f"📝 TESSDATA_PREFIX: {tessdata_path}")
    
    return True

def testar_tesseract():
    """Testa se o Tesseract está funcionando"""
    print("\n🧪 Testando Tesseract...")
    
    try:
        import pytesseract
        
        # Verificar idiomas disponíveis
        print("Idiomas disponíveis:")
        tesseract_path = Path(pytesseract.pytesseract.tesseract_cmd).parent
        tessdata_path = tesseract_path / "tessdata"
        
        if tessdata_path.exists():
            arquivos = list(tessdata_path.glob("*.traineddata"))
            for arquivo in arquivos:
                print(f"  ✅ {arquivo.stem}")
        else:
            print(f"  ⚠️ Pasta tessdata não encontrada: {tessdata_path}")
        
        # Testar versão
        import subprocess
        result = subprocess.run([pytesseract.pytesseract.tesseract_cmd, "--version"], 
                              capture_output=True, text=True)
        print(f"\nVersão Tesseract:")
        print(result.stdout)
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar Tesseract: {e}")
        return False

if __name__ == "__main__":
    baixar_idioma_tesseract()
    testar_tesseract()
    input("\nPressione Enter para sair...")