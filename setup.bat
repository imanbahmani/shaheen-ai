@echo off
:: ═══════════════════════════════════════════════════
::  🦅 Shaheen AI — Windows Setup Script
::  Author: Iman Bahmani (imanbahmani@gmail.com)
:: ═══════════════════════════════════════════════════

echo.
echo  ========================================
echo   🦅 Shaheen AI — Setup
echo  ========================================
echo.

:: Check if conda is available
where conda >nul 2>nul
if %errorlevel% neq 0 (
    echo  ❌ Conda not found! Please install Miniconda first:
    echo     https://docs.conda.io/en/latest/miniconda.html
    echo.
    pause
    exit /b 1
)

echo  [1/4] Creating conda environment...
conda create -n shaheen python=3.11 -y
if %errorlevel% neq 0 (
    echo  ⚠️  Environment might already exist, activating...
)

echo.
echo  [2/4] Activating environment...
call conda activate shaheen

echo.
echo  [3/4] Installing dependencies...
pip install -r requirements.txt
pip install Pillow arabic-reshaper python-bidi supervision

echo.
echo  [4/4] Downloading Persian fonts...
if not exist "Vazirmatn-Bold.ttf" (
    curl -L -o Vazirmatn-Bold.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Bold.ttf
)
if not exist "Vazirmatn-Regular.ttf" (
    curl -L -o Vazirmatn-Regular.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Regular.ttf
)

echo.
echo  ========================================
echo   ✅ Setup complete!
echo  ========================================
echo.
echo   To run Shaheen AI:
echo     conda activate shaheen
echo     python main.py --source 0 --configure
echo.
pause
