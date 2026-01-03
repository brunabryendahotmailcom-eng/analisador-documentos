import pandas as pd
from pathlib import Path
from typing import List

class ExcelExporter:
    def export(self, documents, output_path="resultados.xlsx"):
        if not documents:
            print("⚠️ Nenhum documento para exportar")
            return
        
        data = [doc.to_dict() for doc in documents]
        df = pd.DataFrame(data)
        df.to_excel(output_path, index=False)
        print(f"✅ Exportado para: {output_path}")