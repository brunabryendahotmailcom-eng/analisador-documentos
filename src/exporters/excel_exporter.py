import pandas as pd
from pathlib import Path
from typing import List
from tkinter import filedialog, messagebox
import os

class ExcelExporter:
    """Exporta dados para Excel de forma simplificada"""
    
    def export(self, documents: List, output_path: str = None):
        """
        Exporta lista de documentos para Excel
        
        Args:
            documents: Lista de dicionários ou objetos com to_dict()
            output_path: Caminho do arquivo de saída (opcional)
        """
        if not documents:
            print("⚠️ Nenhum documento para exportar")
            return None
        
        try:
            # Converter documentos para dicionários
            data = []
            for doc in documents:
                if hasattr(doc, 'to_dict'):
                    data.append(doc.to_dict())
                else:
                    data.append(doc)  # Já é dicionário
            
            # Criar DataFrame
            df = pd.DataFrame(data)
            
            # Definir caminho de saída
            if output_path is None:
                output_path = filedialog.asksaveasfilename(
                    defaultextension=".xlsx",
                    filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                    initialfile="documentos_extraidos.xlsx"
                )
                
                if not output_path:  # Usuário cancelou
                    print("Exportação cancelada pelo usuário")
                    return None
            
            # Garantir extensão .xlsx
            output_path = Path(output_path)
            if output_path.suffix.lower() != '.xlsx':
                output_path = output_path.with_suffix('.xlsx')
            
            # Exportar
            df.to_excel(output_path, index=False, engine='openpyxl')
            
            print(f"✅ Dados exportados para: {output_path}")
            return str(output_path)
            
        except ImportError:
            print("❌ Pandas/Openpyxl não instalados. Instale com: pip install pandas openpyxl")
            return None
        except Exception as e:
            print(f"❌ Erro ao exportar Excel: {e}")
            return None
    
    def export_single(self, document, output_path: str = None):
        """Exporta um único documento"""
        return self.export([document], output_path)
    
    def quick_export(self, documents: List, filename: str = "resultados.xlsx"):
        """Exporta rapidamente sem diálogo de arquivo"""
        try:
            data = []
            for doc in documents:
                if hasattr(doc, 'to_dict'):
                    data.append(doc.to_dict())
                else:
                    data.append(doc)
            
            df = pd.DataFrame(data)
            df.to_excel(filename, index=False)
            print(f"✅ Exportado rapidamente para: {filename}")
            return True
        except Exception as e:
            print(f"❌ Erro no quick export: {e}")
            return False