# test_cnh_extractor.py
def test_extract_nome_from_cnh():
    extractor = CNHExtractor()
    text = "NOME: JOÃO DA SILVA"
    result = extractor._extract_nome(text)
    assert result == "JOÃO DA SILVA"