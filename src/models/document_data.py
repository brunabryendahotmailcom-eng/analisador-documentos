# src/models/document_data.py
from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any
from datetime import datetime

@dataclass
class DocumentData:
    """Classe para armazenar dados extraídos de documentos"""
    # Identificação básica
    tipo_documento: str = ""
    numero_documento: str = ""
    
    # Dados pessoais
    nome: str = ""
    nome_pai: str = ""
    nome_mae: str = ""
    data_nascimento: str = ""
    nacionalidade: str = "BRASILEIRA"
    naturalidade: str = ""
    
    # Documentos
    rg_numero: str = ""
    rg_orgao: str = ""
    rg_uf: str = ""
    rg_data_emissao: str = ""
    cpf: str = ""
    
    # Endereço
    endereco: str = ""
    municipio: str = ""
    uf: str = ""
    cep: str = ""
    
    # CNH específico
    numero_registro: str = ""
    categoria: str = ""
    validade: str = ""
    primeira_habilitacao: str = ""
    
    # Metadados
    data_processamento: str = ""
    arquivo_origem: str = ""
    confianca: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte para dicionário"""
        return asdict(self)
    
    def to_json(self) -> str:
        """Converte para JSON"""
        import json
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)
    
    @property
    def idade(self) -> Optional[int]:
        """Calcula idade a partir da data de nascimento"""
        try:
            nasc = datetime.strptime(self.data_nascimento, "%d/%m/%Y")
            hoje = datetime.now()
            return hoje.year - nasc.year - ((hoje.month, hoje.day) < (nasc.month, nasc.day))
        except:
            return None