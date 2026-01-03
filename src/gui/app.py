# src/gui/app.py
import sys
from pathlib import Path

# Adicionar src ao path
src_path = Path(__file__).parent.parent.parent
sys.path.insert(0, str(src_path))

from src.gui.main_window import MainWindow

def run_gui():
    """Inicia a interface gráfica"""
    try:
        app = MainWindow()
        app.run()
    except Exception as e:
        print(f"Erro ao iniciar interface: {e}")
        import traceback
        traceback.print_exc()
        input("Pressione Enter para sair...")

if __name__ == "__main__":
    run_gui()