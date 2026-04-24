# Kokoro TTS - Professional Text-to-Speech Generator

## 🚀 Quick Start

### Option 1: Desktop Application (Recommended)
The application is now registered in your system's Applications menu.
- Search for "Kokoro TTS" in your application launcher
- Click to launch

### Option 2: Terminal Launcher
```bash
kokoro-tts
```

### Option 3: Direct Launch
```bash
cd /home/sourabh/Kokoro-Local-Gui
python main.py
```

### Option 4: Docker (Professional Deployment)
```bash
# Build the image
docker build -t kokoro-tts .

# Run with GPU acceleration
docker run -it --gpus all kokoro-tts
```

## 🎤 Available Voices

### English (54 voices total)
- **af_bella** - American English Female (Quality: A)
- **af_heart** - American English Female (Quality: A)
- **bf_emma** - British English Female (Quality: B)
- **bf_isabella** - British English Female (Quality: B)
- And 50 more voices...

### Other Languages
- Japanese (4 voices)
- Mandarin Chinese (4 voices)
- Spanish (3 voices)
- French, Hindi, Italian, Portuguese, and more

## 🎛️ Features

- ✅ **GPU-Accelerated** - Real-time synthesis with CUDA
- ✅ **High Quality Models** - Kokoro-82M v1.0
- ✅ **Voice Mixing** - Combine two voices
- ✅ **Audiobook Mode** - EPUB/TXT support with chapter splitting
- ✅ **Project System** - Save and resume work
- ✅ **Multiple Output Formats** - WAV, MP3
- ✅ **Adjustable Parameters** - Speed, pitch, sample rate
- ✅ **Drag & Drop** - Easy file loading

## 📁 File Structure

```
kokoro-tts-gui/
├── main.py              # Application entry point
├── ui_main.py          # GUI interface
├── tts_wrapper.py      # Core TTS engine
├── models.py           # Voice definitions
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker container
├── run_kokoro.sh       # Terminal launcher
└── README.md           # This file
```

## 🐳 Docker Usage

### Build
```bash
docker build -t kokoro-tts .
```

### Run with GPU
```bash
docker run -it --gpus all -v $(pwd)/output:/app/output kokoro-tts
```

### Run with CPU
```bash
docker run -it -v $(pwd)/output:/app/output kokoro-tts
```

## 🎧 Audio Output

The application generates high-quality WAV files that can be:
- Played directly through system audio
- Exported to MP3 format
- Sent to Bluetooth speakers
- Used with any media player

### Audio Settings
- Sample rates: 24kHz (high quality), 16kHz (balanced)
- Formats: WAV, MP3
- Compatible with all standard audio players

## 🛠️ Troubleshooting

### No Audio Output
1. **Install ffmpeg** (required for audio processing):
   ```bash
   sudo apt-get install ffmpeg
   ```

2. **Check system audio**:
   - Verify volume is not muted
   - Ensure Bluetooth is connected (if using wireless)
   - Test with speakers and headphones

3. **Verify file generation**:
   - Check that WAV files are created in output directory
   - Files should have audio content (not silent)

### First Run Issues
- Downloads model weights (~300MB) on first run
- May take 2-5 minutes for initial setup
- Subsequent runs are faster

### Bluetooth Audio
- Connect Bluetooth device in system settings
- Select output device in your desktop environment
- Test with a simple synthesis task

## 📋 System Requirements

| Requirement | Minimum | Recommended |
|------------|---------|-------------|
| OS | Ubuntu 20.04+ | Ubuntu 22.04+ |
| RAM | 4GB | 8GB+ |
| Storage | 2GB | 5GB+ |
| GPU | None | NVIDIA CUDA |
| Python | 3.10+ | 3.12+ |

## 🌐 Applications Menu Integration

The desktop file is automatically registered:
- **Location**: `~/.local/share/applications/kokoro-tts.desktop`
- **Category**: AudioVideo;Audio;Speech;
- **Search**: "Kokoro TTS" in application launcher

## 📚 Resources

- [Kokoro-82M Model](https://huggingface.co/hexgrad/Kokoro-82M)
- [Kokoro GitHub](https://github.com/hexgrad/Kokoro-82M)
- [Kokoro-Local-Gui](https://github.com/AcTePuKc/Kokoro-Local-Gui)

## 💡 Quick Example

```python
from kokoro import KPipeline

pipeline = KPipeline()
text = "Welcome to professional text-to-speech!"

for i, (gs, ps, audio) in enumerate(pipeline.generate(text, voice='af_bella')):
    # Process each segment
    print(f"Segment {i}: probability {ps}")
```

## 🎯 Professional Features

1. **Production-Ready**: Stable and tested
2. **Offline Capable**: No internet required after installation
3. **Customizable**: Voice, speed, pitch control
4. **Batch Processing**: Handle multiple files
5. **Export Options**: Multiple audio formats
6. **Cross-Platform**: Works on Linux, Windows, macOS (via Docker)

## 📞 Support

For issues or questions:
- Check the troubleshooting section
- Review the Kokoro documentation
- Verify system requirements are met
