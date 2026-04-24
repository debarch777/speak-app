# 🎙️ KaloTTS - Fast Linux Text-to-Speech

## ⚡ Overview
Production-ready Text-to-Speech system for Linux. **5-minute setup**, **54 voices**, **GPU acceleration**, **Bluetooth ready**.

## 🚀 Quick Start
```bash
./install_kokoro_tts.sh
python main.py
```

## 📊 Features
- ✅ 54 voices, 8 languages
- ✅ GPU-accelerated (CUDA)
- ✅ Bluetooth audio output
- ✅ Speed control (0.5x-2.0x)
- ✅ Professional GUI
- ✅ Zero configuration

## 🎤 Voices
- English: af_bella, af_heart, bf_emma, bf_isabella (+46 more)
- Japanese, Mandarin, Spanish, French, Hindi, Italian, Portuguese

## 📁 Files
- `main.py` - GUI application
- `tts_wrapper.py` - TTS engine
- `models.py` - Voice definitions
- `run_kokoro.sh` - Quick launcher
- `install_kokoro_tts.sh` - Installer
- `POST_TO_SOCIAL.md` - Social media templates

## 🐳 Docker
```bash
docker build -t kalo-tts .
docker run -it --gpus all kalo-tts
```

## 📝 License
MIT
