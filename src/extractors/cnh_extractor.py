class CNHExtractor(BaseExtractor):
    def extract(self, text, image=None):
        # Lógica específica para CNH
        nome = self._extract_nome(text)
        cpf = self._extract_cpf(text)
        # ... outros campos
        return DocumentData(nome=nome, cpf=cpf)