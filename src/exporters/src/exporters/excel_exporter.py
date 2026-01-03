# src/exporters/excel_exporter.py
import pandas as pd
from pathlib import Path
from typing import List
from datetime import datetime

from src.models.document_data import DocumentData
from src.utils.logger import logger

class ExcelExporter:
    """Exporta dados para Excel"""
    
    def export(self, documents: List[DocumentData], output_path: str = None):
        """
        Exporta lista de documentos para Excel
        
        Args:
            documents: Lista de DocumentData
            output_path: Caminho do arquivo de saída
        """
        if not documents:
            logger.warning("Nenhum documento para exportar")
            return
        
        # Criar DataFrame
        data = []
        for doc in documents:
            row = doc.to_dict()
            data.append(row)
        
        df = pd.DataFrame(data)
        
        # Definir caminho padrão se não fornecido
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"documentos_extraidos_{timestamp}.xlsx"
        
        # Garantir extensão .xlsx
        output_path = Path(output_path)
        if output_path.suffix.lower() != '.xlsx':
            output_path = output_path.with_suffix('.xlsx')
        
        # Garantir que diretório existe
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Exportar para Excel
        try:
            df.to_excel(output_path, index=False, engine='openpyxl')
            logger.info(f"Dados exportados para: {output_path}")
            print(f"✅ Exportado: {output_path}")
            
            # Estatísticas
            print(f"📊 {len(documents)} registros exportados")
            print(f"📁 Colunas: {', '.join(df.columns)}")
            
        except Exception as e:
            logger.error(f"Erro ao exportar Excel: {e}")
            raise
    
    def export_single(self, document: DocumentData, output_path: str = None):
        """Exporta um único documento"""
        self.export([document], output_path)