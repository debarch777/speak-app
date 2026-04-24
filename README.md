# Kokoro TTS - Professional Text-to-Speech

## Quick Start (GUI)

### Launch Application
```bash
cd /home/sourabh/Kokoro-Local-Gui
python main.py
```

### Or use desktop shortcut
Find "Kokoro TTS" in Applications menu.

## Docker Deployment

```bash
# Build
docker build -t kokoro-tts .

# Run with GPU
docker run -it --gpus all kokoro-tts
```

## Features
- GPU-accelerated inference
- 54 voices across 8 languages
- Voice mixing
- Audiobook mode with EPUB
- Project management

## Audio Output
- WAV (24kHz, 16kHz)
- MP3
- System audio with ffmpeg

## Requirements
- ffmpeg for audio processing
- NVIDIA GPU with CUDA (recommended)
- 4GB RAM minimum

## Troubleshooting
If no audio:
1. Install ffmpeg: sudo apt-get install ffmpeg
2. Check system audio settings
3. Verify Bluetooth is connected
