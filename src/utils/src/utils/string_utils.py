# src/utils/string_utils.py
import re
import unicodedata
from typing import Optional

def clean_text(text: str) -> str:
    """Limpa e normaliza texto"""
    if not text:
        return ""
    
    # Remover caracteres especiais problemáticos
    text = unicodedata.normalize('NFKC', text)
    
    # Substituir múltiplos espaços/quebras por um espaço
    text = re.sub(r'\s+', ' ', text)
    
    # Corrigir quebras de linha mal formadas
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)
    
    # Remover espaços no início/fim
    text = text.strip()
    
    return text

def normalize_spaces(text: str) -> str:
    """Normaliza espaços em branco"""
    return ' '.join(text.split())

def extract_cpf(text: str) -> Optional[str]:
    """Extrai CPF do texto"""
    patterns = [
        r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b',
        r'\b\d{11}\b'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            cpf = match.group()
            if len(cpf) == 11:  # Sem pontuação
                cpf = f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
            return cpf
    return None

def validate_cpf(cpf: str) -> bool:
    """Valida CPF brasileiro"""
    # Remove pontuação
    cpf = re.sub(r'\D', '', cpf)
    
    if len(cpf) != 11:
        return False
    
    # Verifica se todos dígitos são iguais
    if cpf == cpf[0] * 11:
        return False
    
    # Validação dos dígitos verificadores
    for i in range(9, 11):
        value = sum((int(cpf[num]) * ((i+1) - num) for num in range(0, i)))
        digit = ((value * 10) % 11) % 10
        if digit != int(cpf[i]):
            return False
    
    return True

def extract_date(text: str) -> Optional[str]:
    """Extrai data no formato dd/mm/yyyy"""
    pattern = r'\b(\d{2}/\d{2}/\d{4})\b'
    match = re.search(pattern, text)
    return match.group(1) if match else None