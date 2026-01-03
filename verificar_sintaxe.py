# verificar_sintaxe.py
import ast
from pathlib import Path

def verificar_arquivo_py(caminho_arquivo):
    """Verifica se um arquivo Python tem sintaxe válida"""
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            conteudo = f.read()
        
        # Tentar compilar
        ast.parse(conteudo)
        return True, "✅ Sintaxe OK"
    except SyntaxError as e:
        return False, f"❌ Erro de sintaxe: {e}"
    except Exception as e:
        return False, f"❌ Outro erro: {e}"

print("🔍 Verificando sintaxe dos arquivos Python...")
print("=" * 50)

arquivos_para_verificar = [
    'src/document_processor.py',
    'src/ocr_engine.py', 
    'src/gui/main_window.py',
    'src/utils/logger.py',
    'src/models/document_data.py'
]

for arquivo in arquivos_para_verificar:
    caminho = Path(arquivo)
    if caminho.exists():
        ok, mensagem = verificar_arquivo_py(caminho)
        print(f"{arquivo}: {mensagem}")
    else:
        print(f"{arquivo}: ❌ Arquivo não encontrado")

print("\n" + "=" * 50)
input("Pressione Enter para sair...")