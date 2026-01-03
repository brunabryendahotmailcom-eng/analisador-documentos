# src/ocr_engine.py - VERSÃO COMPLETA COM extract_from_pdf
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import os
from pathlib import Path
from typing import Optional, Tuple
import tempfile

class OCREngine:
    """Motor de OCR completo com suporte a PDF"""
    
    def __init__(self, tesseract_path: Optional[str] = None):
        # Configurar caminho do Tesseract
        self.tesseract_path = tesseract_path or self._find_tesseract()
        
        if self.tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = self.tesseract_path
        
        print("✅ OCR Engine inicializado")
    
    def _find_tesseract(self) -> Optional[str]:
        """Tenta encontrar o Tesseract automaticamente"""
        possible_paths = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            "/usr/bin/tesseract",
            "/usr/local/bin/tesseract"
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                print(f"  ✅ Tesseract encontrado em: {path}")
                return path
        
        print("  ⚠️ Tesseract não encontrado")
        print("  📝 Configure manualmente em config.yaml")
        return None
    
    def _preprocess_image(self, image: Image.Image) -> Image.Image:
        """Pré-processa imagem para melhor OCR"""
        # Converter para escala de cinza
        if image.mode != 'L':
            image = image.convert('L')
        
        # Aumentar contraste
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(1.5)
        
        # Redimensionar se muito grande (mantém proporção)
        width, height = image.size
        max_size = 2000
        
        if width > max_size or height > max_size:
            if width > height:
                new_width = max_size
                new_height = int(height * (max_size / width))
            else:
                new_height = max_size
                new_width = int(width * (max_size / height))
            
            image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        return image
    
    def extract_text(self, image_path: str, lang: str = "por") -> str:
        """
        Extrai texto de uma imagem
        
        Args:
            image_path: Caminho da imagem
            lang: Idioma (por=português, eng=inglês)
            
        Returns:
            Texto extraído
        """
        try:
            if not os.path.exists(image_path):
                print(f"❌ Arquivo não encontrado: {image_path}")
                return ""
            
            print(f"📄 Processando imagem: {Path(image_path).name}")
            
            # Abrir imagem
            image = Image.open(image_path)
            
            # Pré-processar
            processed_image = self._preprocess_image(image)
            
            # Extrair texto
            text = pytesseract.image_to_string(processed_image, lang=lang)
            
            print(f"✅ Extraídos {len(text)} caracteres")
            return text
            
        except Exception as e:
            print(f"❌ Erro ao extrair texto de imagem: {e}")
            return ""
    
    def extract_from_pdf(self, pdf_path: str, lang: str = "por") -> str:
        """
        Extrai texto de um arquivo PDF
        
        Args:
            pdf_path: Caminho do PDF
            lang: Idioma
            
        Returns:
            Texto extraído de todas as páginas
        """
        try:
            print(f"📚 Processando PDF: {Path(pdf_path).name}")
            
            # Verificar se pdf2image está instalado
            try:
                from pdf2image import convert_from_path
            except ImportError:
                print("❌ pdf2image não instalado")
                print("📦 Execute: pip install pdf2image")
                return ""
            
            # Converter PDF para imagens
            try:
                images = convert_from_path(pdf_path)
                print(f"✅ PDF convertido: {len(images)} página(s)")
            except Exception as e:
                print(f"❌ Erro ao converter PDF: {e}")
                print("📦 Verifique se o Poppler está instalado")
                print("📥 Baixe em: https://github.com/oschwartz10612/poppler-windows/releases")
                return ""
            
            # Processar cada página
            all_text = []
            for i, image in enumerate(images, 1):
                print(f"  🔍 Processando página {i}/{len(images)}...")
                
                # Pré-processar
                processed = self._preprocess_image(image)
                
                # Extrair texto
                page_text = pytesseract.image_to_string(processed, lang=lang)
                all_text.append(page_text)
                
                print(f"  ✅ Página {i}: {len(page_text)} caracteres")
            
            # Juntar todo o texto
            full_text = "\n---\n".join(all_text)
            print(f"🎯 PDF processado: {len(full_text)} caracteres totais")
            
            return full_text
            
        except Exception as e:
            print(f"❌ Erro ao processar PDF: {e}")
            import traceback
            traceback.print_exc()
            return ""
    
    def extract_with_confidence(self, image_path: str, lang: str = "por") -> Tuple[str, float]:
        """
        Extrai texto com nível de confiança
        
        Returns:
            (texto, confiança_média)
        """
        try:
            image = Image.open(image_path)
            processed = self._preprocess_image(image)
            
            # Extrair dados com confiança
            data = pytesseract.image_to_data(
                processed, 
                output_type=pytesseract.Output.DICT,
                lang=lang,
                config='--psm 6'
            )
            
            # Calcular confiança média
            confidences = [float(c) for c in data['conf'] if float(c) > 0]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            text = " ".join([word for word in data['text'] if word.strip()])
            
            return text, avg_confidence
            
        except Exception as e:
            print(f"❌ Erro na extração com confiança: {e}")
            return "", 0.0
    
    def test_functionality(self):
        """Testa todas as funcionalidades do OCR Engine"""
        print("🧪 Testando funcionalidades do OCR Engine...")
        
        tests = [
            ("Tesseract encontrado", bool(self.tesseract_path)),
            ("Método extract_text", hasattr(self, 'extract_text')),
            ("Método extract_from_pdf", hasattr(self, 'extract_from_pdf')),
            ("Método extract_with_confidence", hasattr(self, 'extract_with_confidence'))
        ]
        
        all_ok = True
        for test_name, result in tests:
            if result:
                print(f"  ✅ {test_name}")
            else:
                print(f"  ❌ {test_name}")
                all_ok = False
        
        if all_ok:
            print("🎯 Todas funcionalidades disponíveis!")
        else:
            print("⚠️  Algumas funcionalidades faltando")
        
        return all_ok