# src/document_processor.py - VERSÃO SIMPLIFICADA SEM TIPOS
import re
from pathlib import Path

from src.models.document_data import DocumentData

class DocumentProcessor:
    """Processador de documentos simplificado"""
    
    def __init__(self):
        print("📄 DocumentProcessor inicializado")
    
    def extract_basic_info(self, text: str) -> DocumentData:
        """Extrai informações básicas do texto"""
        data = DocumentData()
        
        # Converter para maiúsculas para facilitar busca
        text_upper = text.upper()
        
        # Nome
        nome_match = re.search(r'NOME[\s:]*([A-ZÀ-Ü\s]+?)(?:\n|$|CPF|RG)', text_upper)
        if nome_match:
            data.nome = ' '.join(nome_match.group(1).split())
        
        # CPF
        cpf_match = re.search(r'CPF[\s:]*(\d{3}\.\d{3}\.\d{3}-\d{2})', text_upper)
        if cpf_match:
            data.cpf = cpf_match.group(1)
        else:
            # Tentar encontrar CPF em qualquer lugar
            cpf_anywhere = re.search(r'\d{3}\.\d{3}\.\d{3}-\d{2}', text)
            if cpf_anywhere:
                data.cpf = cpf_anywhere.group()
        
        # Data de Nascimento
        nasc_match = re.search(r'NASC[\.]?[\s:]*(\d{2}/\d{2}/\d{4})', text_upper)
        if nasc_match:
            data.data_nascimento = nasc_match.group(1)
        
        # RG
        rg_match = re.search(r'RG[\s:]*([A-Z0-9\.\-\s/]+)', text_upper)
        if rg_match:
            rg_text = rg_match.group(1).strip()
            # Separar número e órgão
            if '/' in rg_text:
                parts = rg_text.split('/')
                data.rg_numero = parts[0].strip()
                if len(parts) > 1:
                    data.rg_orgao = parts[1].strip()
            else:
                data.rg_numero = rg_text
        
        # Órgão Emissor
        orgao_match = re.search(r'ORG\.?\s*EXP\.?[\s:]*([A-Z\s/]+)', text_upper)
        if orgao_match:
            data.rg_orgao = orgao_match.group(1).strip()
        
        return data
    
    def detect_document_type(self, text: str) -> str:
        """Detecta o tipo de documento"""
        text_upper = text.upper()
        
        if 'CNH' in text_upper or 'CARTEIRA NACIONAL' in text_upper:
            return 'CNH'
        elif 'RG' in text_upper or 'IDENTIDADE' in text_upper:
            return 'RG'
        elif 'CPF' in text_upper or 'CADASTRO DE PESSOA' in text_upper:
            return 'CPF'
        elif 'PASSAPORTE' in text_upper or 'PASSPORT' in text_upper:
            return 'PASSAPORTE'
        else:
            return 'DESCONHECIDO'
    
    def process(self, file_path):  # Removido type hints problemáticos
        """
        Processa um documento
        
        Args:
            file_path: Caminho do arquivo (str ou Path)
            
        Returns:
            DocumentData ou None se erro
        """
        try:
            path = Path(file_path)
            if not path.exists():
                print(f"❌ Arquivo não encontrado: {file_path}")
                return None
            
            print(f"🔍 Processando: {path.name}")
            
            # Inicializar OCR Engine
            from src.ocr_engine import OCREngine
            ocr = OCREngine()
            
            # Extrair texto baseado no tipo de arquivo
            if path.suffix.lower() == '.pdf':
                text = ocr.extract_from_pdf(str(path))
            else:
                text = ocr.extract_text(str(path))
            
            if not text or len(text.strip()) < 10:
                print(f"⚠️ Texto não extraído ou muito curto: {path.name}")
                return None
            
            # Detectar tipo e extrair informações
            doc_type = self.detect_document_type(text)
            data = self.extract_basic_info(text)
            data.tipo_documento = doc_type
            data.arquivo_origem = str(path)
            
            print(f"✅ {doc_type} processado: {data.nome}")
            return data
            
        except Exception as e:
            print(f"❌ Erro ao processar {file_path}: {e}")
            return None