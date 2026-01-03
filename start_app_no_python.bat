@echo off
chcp 65001 > nul
title Analisador de Documentos
color 0A

echo ========================================
echo    ANALISADOR DE DOCUMENTOS
echo ========================================
echo.

REM Verificar se o .exe existe
if exist "dist\AnalisadorDocumentos.exe" (
    echo ✅ Executável encontrado
    echo 🚀 Iniciando aplicação...
    echo.
    timeout /t 2 /nobreak > nul
    start "" "dist\AnalisadorDocumentos.exe"
    exit /b 0
)

REM Se não tiver .exe, verificar Python
echo ⚠️  Executável não encontrado
echo.
echo 📦 Iniciando modo com Python...
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERRO: Python não está instalado!
    echo.
    echo 📥 SOLUÇÃO:
    echo 1. Baixe Python: https://www.python.org/downloads/
    echo 2. Instale e MARQUE "Add Python to PATH"
    echo 3. Reexecute este programa
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado
echo ⚙️  Verificando dependências...
echo.

REM Verificar requirements.txt
if exist "requirements.txt" (
    echo 📦 Instalando/atualizando dependências...
    pip install -r requirements.txt
) else (
    echo ⚠️  Arquivo requirements.txt não encontrado
)

echo.
echo 🚀 Iniciando interface gráfica...
echo.
python main_gui.py

pause