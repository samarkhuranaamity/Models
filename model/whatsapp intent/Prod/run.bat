@echo off
title WhatsApp Intent Engine v1

echo =========================================
echo   WhatsApp Intent Engine v1 - Auto Setup
echo =========================================
echo.

:: -------------------------
:: CHECK PYTHON
:: -------------------------
where python >nul 2>nul
if errorlevel 1 (
    echo ❌ Python not found.
    echo Opening Python download page...
    start https://www.python.org/downloads/windows/
    echo.
    echo 👉 Install Python and MAKE SURE:
    echo    [✓] Add Python to PATH is checked
    echo.
    pause
    exit
)

echo ✅ Python found.

:: -------------------------
:: CHECK PIP
:: -------------------------
python -m pip --version >nul 2>nul
if errorlevel 1 (
    echo ❌ pip not found. Fixing...
    python -m ensurepip --upgrade >nul 2>nul
)

echo ✅ pip available.

:: -------------------------
:: INSTALL REQUIREMENTS (SILENT)
:: -------------------------
echo.
echo 📦 Preparing required packages...
python -m pip install --upgrade pip >nul 2>nul
python -m pip install -r requirements.txt >nul 2>nul

echo ✅ All requirements satisfied.
echo.

:: -------------------------
:: RUN ENGINE
:: -------------------------
echo =========================================
echo   Starting WhatsApp Intent Engine
echo =========================================
echo Type 'exit' to quit
echo.

python run.py

pause
