#!/bin/bash
# ═══════════════════════════════════════════════════
#  🦅 Shaheen AI — macOS / Linux Setup Script
#  Author: Iman Bahmani (imanbahmani@gmail.com)
# ═══════════════════════════════════════════════════

echo ""
echo " ========================================"
echo "  🦅 Shaheen AI — Setup"
echo " ========================================"
echo ""

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo " ❌ Conda not found! Please install Miniconda first:"
    echo "    https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

echo " [1/4] Creating conda environment..."
conda create -n shaheen python=3.11 -y

echo ""
echo " [2/4] Activating environment..."
eval "$(conda shell.bash hook)"
conda activate shaheen

echo ""
echo " [3/4] Installing dependencies..."
pip install -r requirements.txt
pip install Pillow arabic-reshaper python-bidi supervision

echo ""
echo " [4/4] Downloading Persian fonts..."
[ ! -f "Vazirmatn-Bold.ttf" ] && curl -L -o Vazirmatn-Bold.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Bold.ttf
[ ! -f "Vazirmatn-Regular.ttf" ] && curl -L -o Vazirmatn-Regular.ttf https://github.com/rastikerdar/vazirmatn/raw/master/fonts/ttf/Vazirmatn-Regular.ttf

echo ""
echo " ========================================"
echo "  ✅ Setup complete!"
echo " ========================================"
echo ""
echo "  To run Shaheen AI:"
echo "    conda activate shaheen"
echo "    python main.py --source 0 --configure"
echo ""
