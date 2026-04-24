# 🔊 SpeakApp - Text-to-Speech Desktop

## Overview
Production-ready Text-to-Speech with **54 voices**, **GPU acceleration**, **Bluetooth audio**, and **one-command install**.

## 🤖 AI Agent Install
```
Install SpeakApp TTS: https://github.com/debarch777/speak-app
```

## Quick Start
```bash
./install_kokoro_tts.sh
python main.py
```

## Features
- ✅ 54 voices, 8 languages
- ✅ GPU-accelerated (CUDA)
- ✅ Bluetooth audio output
- ✅ Speed control (0.5x-2.0x)
- ✅ Professional GUI
- ✅ Zero configuration
- ✅ Cross-platform (Linux, macOS, Windows)

## Voices
- English: af_bella, af_heart, bf_emma, bf_isabella (+46 more)
- Japanese, Mandarin, Spanish, French, Hindi, Italian, Portuguese

## Files
- `main.py` - GUI application
- `tts_wrapper.py` - TTS engine
- `models.py` - Voice definitions
- `run_kokoro.sh` - Quick launcher
- `install_kokoro_tts.sh` - Auto-installer

## Docker
```bash
docker build -t speak-app .
docker run -it --gpus all speak-app
```

## License
MIT
