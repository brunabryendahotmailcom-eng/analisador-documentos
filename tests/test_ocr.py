# test_ocr.py
from src.ocr_engine import OCREngine

ocr = OCREngine()
text = ocr.extract_text("teste.jpg")
print(text)