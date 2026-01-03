import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent / "src"))

print("🧪 Testando importações...")

try:
    from src.utils.logger import logger
    print("✅ Logger importado")
except ImportError as e:
    print(f"❌ Erro no logger: {e}")

try:
    from models.document_data import DocumentData
    print("✅ DocumentData importado")
    
    # Testar criação
    doc = DocumentData(
        nome="TESTE",
        cpf="123.456.789-00"
    )
    print(f"✅ Documento criado: {doc.nome}")
except ImportError as e:
    print(f"❌ Erro no DocumentData: {e}")

try:
    from exporters.excel_exporter import ExcelExporter
    print("✅ ExcelExporter importado")
except ImportError as e:
    print(f"❌ Erro no ExcelExporter: {e}")

try:
    from ocr_engine import OCREngine
    print("✅ OCREngine importado")
except ImportError as e:
    print(f"❌ Erro no OCREngine: {e}")

try:
    from gui.main_window import MainWindow
    print("✅ MainWindow importado - TUDO OK!")
    print("\n🎉 Todas as importações funcionaram!")
    print("\nExecute: python main_gui.py")
except ImportError as e:
    print(f"❌ Erro no MainWindow: {e}")
    print("\n📋 Verifique os erros acima")

input("\nPressione Enter para sair...")