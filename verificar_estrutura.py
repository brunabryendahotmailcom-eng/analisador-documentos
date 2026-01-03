from pathlib import Path

estrutura_necessaria = [
    'main_gui.py',
    'requirements.txt',
    'config.yaml',
    'src/__init__.py',
    'src/gui/main_window.py',
    'src/utils/logger.py',
    'src/utils/string_utils.py',
    'src/models/document_data.py',
    'src/exporters/excel_exporter.py',
    'src/ocr_engine.py',
    'src/document_processor.py'
]

print("🔍 Verificando estrutura de pastas...")
current_dir = Path('.')
todos_ok = True

for arquivo in estrutura_necessaria:
    caminho = current_dir / arquivo
    if caminho.exists():
        print(f"✅ {arquivo}")
    else:
        print(f"❌ {arquivo} (FALTANDO)")
        todos_ok = False

if todos_ok:
    print("\n🎉 Todos os arquivos necessários estão presentes!")
else:
    print("\n⚠️  Alguns arquivos estão faltando.")
    print("   Crie os arquivos listados acima ou copie do projeto original.")

input("\nPressione Enter para sair...")