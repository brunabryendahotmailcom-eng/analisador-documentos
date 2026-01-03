# teste_ocr_completo.py
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent))

print("🧪 TESTE COMPLETO DO OCR ENGINE")
print("=" * 50)

try:
    # Importar
    from src.ocr_engine import OCREngine
    
    print("1. Criando OCR Engine...")
    ocr = OCREngine()
    
    print("\n2. Testando funcionalidades...")
    ocr.test_functionality()
    
    print("\n3. Verificando métodos disponíveis...")
    metodos = [m for m in dir(ocr) if not m.startswith('_')]
    print(f"   Métodos disponíveis: {len(metodos)}")
    print(f"   Inclui 'extract_from_pdf'? {'✅' if 'extract_from_pdf' in metodos else '❌'}")
    
    # Testar com um arquivo simples se existir
    print("\n4. Teste manual:")
    print("   Para testar com um PDF, execute:")
    print("   texto = ocr.extract_from_pdf('caminho/do/seu.pdf')")
    print("   print(f'Extraídos {len(texto)} caracteres')")
    
except ImportError as e:
    print(f"❌ Erro de importação: {e}")
except Exception as e:
    print(f"❌ Erro geral: {e}")

print("\n" + "=" * 50)
input("Pressione Enter para sair...")