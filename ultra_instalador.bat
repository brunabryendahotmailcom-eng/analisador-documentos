:: Ultra_Instalador.bat
@echo off
chcp 65001 > nul
title Instalador Completo - Analisador de Documentos
color 0A

echo ========================================
echo    INSTALADOR COMPLETO - v1.0
echo ========================================
echo.

:CHECK_PYTHON
echo 🔍 Verificando Python...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python encontrado
    goto :CHECK_DEPS
)

echo ❌ Python não encontrado
echo.
echo 📥 Instalando Python automaticamente...
echo ⏳ Isso pode levar alguns minutos...
echo.

:: Tentar baixar e instalar Python
set PYTHON_URL=https://www.python.org/ftp/python/3.11.5/python-3.11.5-amd64.exe
set PYTHON_INSTALLER=python_installer.exe

echo Baixando Python 3.11.5...
powershell -Command "(New-Object Net.WebClient).DownloadFile('%PYTHON_URL%', '%PYTHON_INSTALLER%')"

if exist "%PYTHON_INSTALLER%" (
    echo Instalando Python (marque ADD TO PATH)...
    start /wait "" "%PYTHON_INSTALLER%" /quiet InstallAllUsers=1 PrependPath=1
    del "%PYTHON_INSTALLER%"
    
    echo Aguardando configuração...
    timeout /t 5 /nobreak > nul
    
    :: Recarregar PATH
    for /f "skip=2 tokens=1-2*" %%a in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v Path 2^>nul') do (
        set "SYSTEM_PATH=%%c"
    )
    setx PATH "%SYSTEM_PATH%" > nul
) else (
    echo ⚠️ Não foi possível baixar Python automaticamente
    echo.
    echo 📝 Instalação manual necessária:
    echo 1. Acesse: https://www.python.org/downloads/
    echo 2. Baixe e execute o instalador
    echo 3. MARQUE "Add Python to PATH"
    echo 4. Reexecute este programa
    pause
    exit /b 1
)

:CHECK_DEPS
echo.
echo 📦 Verificando dependências...
if not exist "requirements.txt" (
    echo ⚠️ Arquivo requirements.txt não encontrado
    goto :CHECK_TESSERACT
)

echo Instalando bibliotecas necessárias...
pip install --upgrade pip
pip install -r requirements.txt

:CHECK_TESSERACT
echo.
echo 🔍 Verificando Tesseract OCR...
where tesseract >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Tesseract encontrado
    goto :LAUNCH_APP
)

echo ⚠️ Tesseract não encontrado
echo Tentando configurar automaticamente...

:: Criar config.yaml com caminho padrão
(
echo ocr:
echo   tesseract_path: ""
echo   languages: ["por", "eng"]
echo paths:
echo   poppler: ""
) > config.yaml

echo 📝 Configure o Tesseract após iniciar o programa
echo Caminho padrão: C:\Program Files\Tesseract-OCR\tesseract.exe

:LAUNCH_APP
echo.
echo 🎉 Instalação concluída!
echo 🚀 Iniciando Analisador de Documentos...
echo.
timeout /t 3 /nobreak > nul

:: Tentar executar
if exist "main_gui.py" (
    python main_gui.py
) else (
    echo ❌ Arquivo principal não encontrado
    echo Verifique se todos arquivos estão na pasta
)

pause