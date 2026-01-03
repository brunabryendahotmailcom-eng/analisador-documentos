from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class DocumentData:
    tipo_documento: str = ""
    nome: str = ""
    nome_pai: str = ""
    nome_mae: str = ""
    data_nascimento: str = ""
    rg_numero: str = ""
    rg_orgao: str = ""
    cpf: str = ""
    numero_registro: str = ""
    categoria: str = ""
    validade: str = ""
    primeira_habilitacao: str = ""
    arquivo_origem: str = ""
    confianca: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)