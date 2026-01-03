@echo off
chcp 65001 > nul
title Instalador Tesseract OCR
color 0B

echo ========================================
echo    INSTALADOR TESSERACT OCR
echo ========================================
echo.

REM Verificar se já está instalado
where tesseract >nul 2>&1
if not errorlevel 1 (
    echo ✅ Tesseract já está instalado!
    tesseract --version
    echo.
    pause
    exit /b 0
)

echo ⚠️  Tesseract não encontrado
echo.
echo 📥 Baixando instalador do Tesseract...
echo.

REM URL do Tesseract para Windows
set TESSERACT_URL=https://github.com/UB-Mannheim/tesseract/releases/download/v5.3.3/tesseract-ocr-w64-setup-5.3.3.20231005.exe
set INSTALLER=tesseract_installer.exe

echo 📦 Baixando instalador...
powershell -Command "(New-Object Net.WebClient).DownloadFile('%TESSERACT_URL%', '%INSTALLER%')"

if exist "%INSTALLER%" (
    echo ✅ Download completo!
    echo.
    echo 🚀 Executando instalador...
    echo 📌 IMPORTANTE: Anote o caminho de instalação!
    echo.
    start /wait "" "%INSTALLER%"
    
    del "%INSTALLER%"
    
    echo.
    echo 🔍 Verificando instalação...
    where tesseract >nul 2>&1
    if not errorlevel 1 (
        echo ✅ Tesseract instalado com sucesso!
        tesseract --version
    ) else (
        echo ⚠️  Tesseract instalado mas não está no PATH
        echo.
        echo 📝 Adicione manualmente ao PATH:
        echo Caminho padrão: C:\Program Files\Tesseract-OCR
    )
) else (
    echo ❌ Falha no download
    echo.
    echo 📝 Instalação manual:
    echo 1. Acesse: https://github.com/UB-Mannheim/tesseract/wiki
    echo 2. Baixe tesseract-ocr-w64-setup-*.exe
    echo 3. Execute o instalador
    echo 4. Adicione ao PATH: C:\Program Files\Tesseract-OCR
)

echo.
echo ⚙️  Configurando no programa...
echo.

REM Criar/atualizar config.yaml com caminho do Tesseract
if not exist config.yaml (
    (
        echo ocr:
        echo   tesseract_path: "C:\Program Files\Tesseract-OCR\tesseract.exe"
        echo paths:
        echo   poppler: "C:\poppler\bin"
    ) > config.yaml
) else (
    echo Configuração atualizada.
)

echo.
echo ✅ Processo concluído!
echo.
pause