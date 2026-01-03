# main.py (atualizado)
"""
Ponto de entrada principal - Suporta CLI e GUI
"""
import sys
import os
from pathlib import Path

# Adicionar src ao path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def main():
    """Função principal"""
    args = sys.argv[1:]
    
    # Verificar argumentos
    if "--gui" in args or "-g" in args or len(args) == 0:
        # Modo GUI
        run_gui_mode()
    else:
        # Modo CLI (linha de comando)
        run_cli_mode(args)

def run_gui_mode():
    """Executa a interface gráfica"""
    try:
        from src.gui.main_window import MainWindow
        print("🚀 Iniciando interface gráfica...")
        app = MainWindow()
        app.run()
    except ImportError as e:
        print(f"❌ Erro ao carregar interface gráfica: {e}")
        print("Instale as dependências: pip install customtkinter")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        sys.exit(1)

def run_cli_mode(args):
    """Executa o modo linha de comando"""
    from src.document_processor import DocumentProcessor
    from src.exporters.excel_exporter import ExcelExporter
    
    processor = DocumentProcessor()
    
    if len(args) == 1:
        path = args[0]
        if os.path.isdir(path):
            # Processar pasta
            print(f"📁 Processando pasta: {path}")
            results = processor.batch_process(path)
            
            if results:
                print(f"✅ {len(results)} documentos processados")
                
                # Exportar
                exporter = ExcelExporter()
                output_file = "resultados_cli.xlsx"
                exporter.export(results, output_file)
                print(f"📊 Exportado para: {output_file}")
            else:
                print("❌ Nenhum documento processado")
        else:
            # Processar arquivo único
            print(f"📄 Processando: {path}")
            result = processor.process(path)
            
            if result:
                print("\n✅ Dados extraídos:")
                print(f"   Nome: {result.nome}")
                print(f"   CPF: {result.cpf}")
                print(f"   Data Nasc.: {result.data_nascimento}")
                print(f"   RG: {result.rg_numero}")
                print(f"   Órgão: {result.rg_orgao}")
                print(f"   Confiança: {result.confianca:.1f}%")
            else:
                print("❌ Falha ao processar documento")
    else:
        print("Uso: python main.py [caminho_do_arquivo]")
        print("     python main.py --gui  (para interface gráfica)")

if __name__ == "__main__":
    main()