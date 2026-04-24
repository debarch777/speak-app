#!/bin/bash
# Complete Setup Verification Script

echo "=========================================="
echo "Kokoro TTS - Setup Verification"
echo "=========================================="
echo ""

# Check Python environment
echo "1. Python Environment:"
python --version
echo ""

# Check dependencies
echo "2. Required Packages:"
for pkg in torch transformers pydub soundfile pyside6 misaki kokoro; do
    if python -c "import $pkg" 2>/dev/null; then
        echo "   ✓ $pkg - INSTALLED"
    else
        echo "   ✗ $pkg - MISSING"
    fi
done
echo ""

# Check files
echo "3. Application Files:"
cd /home/sourabh/Kokoro-Local-Gui
for file in main.py ui_main.py tts_wrapper.py models.py requirements.txt README.md run_kokoro.sh; do
    if [ -f "$file" ]; then
        echo "   ✓ $file"
    else
        echo "   ✗ $file - MISSING"
    fi
done
echo ""

# Check desktop file
echo "4. Desktop Integration:"
if [ -f "$HOME/.local/share/applications/kokoro-tts.desktop" ]; then
    echo "   ✓ Desktop file created"
else
    echo "   ✗ Desktop file not found"
fi
echo ""

# Test import
echo "5. Testing Import:"
if python -c "from kokoro import KPipeline; print('   ✓ Kokoro TTS ready')" 2>&1 | grep -q "ready"; then
    echo "   ✓ Application can be launched"
else
    echo "   ✗ Import test failed"
fi
echo ""

echo "=========================================="
echo "Setup Complete! How to Launch:"
echo "=========================================="
echo "1. Desktop: Search 'Kokoro TTS' in Applications"
echo "2. Terminal: run 'kokoro-tts'"
echo "3. Direct:   cd /home/sourabh/Kokoro-Local-Gui && python main.py"
echo "4. Docker:   docker run -it --gpus all kokoro-tts"
