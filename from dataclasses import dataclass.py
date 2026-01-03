from dataclasses import dataclass

@dataclass
class DocumentData:
    nome: str
    nome_pai: str
    nome_mae: str
    data_nascimento: str
    rg_numero: str
    rg_orgao: str
    cpf: str
    tipo_documento: str