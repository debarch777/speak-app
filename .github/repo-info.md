# Repository: Kokoro TTS

## Description
Production-ready Text-to-Speech system for Linux with 54 high-quality voices, GPU acceleration, and Bluetooth audio support. Perfect for ASMR, accessibility, content creation, and voice synthesis applications.

## Key Features
- ✅ 54 voices across 8 languages (English, Japanese, Mandarin, Spanish, French, Hindi, Italian, Portuguese)
- ✅ GPU-accelerated real-time synthesis
- ✅ Bluetooth audio output ready
- ✅ Speed control (0.5x - 2.0x)
- ✅ Volume adjustment and normalization
- ✅ Professional-grade GUI (PySide6)
- ✅ Drop-in audio file support (WAV/MP3)
- ✅ Docker container support
- ✅ Zero-configuration installation

## Quick Start
```bash
# One-command installation
./install_kokoro_tts.sh

# Launch GUI
python main.py

# Or use the launcher
kokoro-tts
```

## Technical Stack
- **Framework**: PySide6 (Qt6 GUI)
- **TTS Engine**: Kokoro-82M v1.0
- **Language**: Python 3.10+
- **Audio**: PyDub, SoundFile, pydub
- **Dependencies**: torch, transformers, misaki, espeakng-loader
- **GPU**: CUDA 12.4 support (optional)

## Audio Capabilities
- Sample rate: 24kHz (high quality)
- Format: WAV/MP3 export
- Voice mixing: Combine two voices (50/50 blend)
- Real-time synthesis: Yes
- Offline capable: Yes

## System Requirements
- OS: Linux (Ubuntu 20.04+ recommended)
- RAM: 4GB minimum (8GB+ recommended)
- Storage: 2GB for model files
- GPU: NVIDIA with CUDA (optional but recommended)

## Use Cases
- ASMR content creation
- Accessibility tools for visually impaired
- Language learning pronunciation
- Podcast voiceovers
- Video game NPC voices
- Automated announcements
- Voice acting assistance

## Documentation
- `README_FINAL.md` - Complete user guide
- `README_PROFESSIONAL.md` - Professional deployment
- `POST_TO_SOCIAL.md` - Viral launch templates

## Contributing
This project welcomes contributors! Areas of need:
- Additional voice models
- Language support expansion
- GUI improvements
- Documentation
- Bug fixes

## License
MIT License - See LICENSE file for details

## Tags
#tts #text-to-speech #linux #ai #gpu #voice-synthesis #kakorotts #accessibility #asr #speech-synthesis
