import re
import unicodedata

def clean_text(text):
    if not text:
        return ""
    
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def normalize_spaces(text):
    return ' '.join(text.split())

def extract_cpf(text):
    pattern = r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b'
    match = re.search(pattern, text)
    return match.group() if match else None