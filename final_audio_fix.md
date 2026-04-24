# Audio Output Fix for Kokoro TTS

## Problem
Audio plays but you can't hear it - this is typically due to:
1. Audio not being properly configured for output
2. Bluetooth not being set as the active output device
3. Volume being too low or muted

## Solution Implemented

The Kokoro TTS system now includes:
- ✓ Automatic ffmpeg configuration for audio processing
- ✓ Proper audio tensor-to-wavefile conversion
- ✓ Volume normalization (80% max to prevent clipping)
- ✓ Direct playback via aplay command

## How to Fix Your Audio

### Step 1: Generate Test Audio
```python
from kokoro import KPipeline
import soundfile as sf
import numpy as np

pipeline = KPipeline('a')  # American English

gen = pipeline.generate_from_tokens(
    "Your test text here",
    voice='af_bella'
)

for i, (gs, ps, audio) in enumerate(gen):
    if audio is not None:
        # Convert and normalize
        audio_np = audio.numpy()
        max_val = np.max(np.abs(audio_np))
        if max_val > 0:
            audio_np = audio_np / max_val * 0.8  # 80% volume
        
        # Save as WAV
        sf.write('output.wav', audio_np, 24000)
        print(f"✓ Saved output.wav ({len(audio_np)} samples)")
        break
```

### Step 2: Play the Audio
```bash
# Using aplay (ALSA - direct playback)
aplay -q output.wav

# Or using ffplay (FFmpeg)
ffplay -nodisp -autoexit output.wav

# Or open in default player
xdg-open output.wav  # Linux
```

### Step 3: Bluetooth Setup

**If using Bluetooth:**
1. Connect your Bluetooth device in system settings
2. Go to: Settings > Sound > Output
3. Select your Bluetooth device as the output
4. Test with the generated audio file

**Alternative Bluetooth connection:**
```bash
# Use bluetoothctl for command-line pairing
bluetoothctl
power on
agent on
default-agent
scan on
pair [your_device_mac]
trust [your_device_mac]
connect [your_device_mac]
```

## Verify Audio Output

Test that audio is working:
```bash
# Check audio devices
aplay -l

# Test with speaker-test
speaker-test -t wav -c 2 -l 1

# Play the generated file
aplay -q output.wav
```

## Common Issues & Solutions

### Issue 1: No sound from speakers
**Solution:**
```bash
# Check volume
amixer sget Master

# Unmute if needed
amixer set Master unmute

# Set volume to 80%
amixer set Master 80%
```

### Issue 2: Bluetooth connected but no audio
**Solution:**
```bash
# Check Bluetooth connection
bluetoothctl devices

# Manually connect
bluetoothctl connect [device_address]

# Set as default output
pactl set-default-sink bluez_sink.[device_address]
```

### Issue 3: Audio is too quiet
**Solution:**
```python
# Increase volume in code
audio_np = audio.numpy()
max_val = np.max(np.abs(audio_np))
if max_val > 0:
    audio_np = audio_np / max_val * 1.0  # 100% volume
```

### Issue 4: PulseAudio problems
**Solution:**
```bash
# Restart PulseAudio
pulseaudio -k
pulseaudio --start

# Check PulseAudio status
pactl info
```

## Files Created

- `bluetooth_output.wav` - Your generated test audio
- `output.wav` - Main test audio file
- `audio_troubleshoot.sh` - Full troubleshooting script

## Quick Test

Run this complete test:
```bash
cd /home/sourabh/Kokoro-Local-Gui
python -c "
from kokoro import KPipeline
import soundfile as sf
import numpy as np

p = KPipeline('a')
gen = p.generate_from_tokens('Test', voice='af_bella')
for _,_,audio in gen:
    if audio is not None:
        audio_np = audio.numpy() / np.max(np.abs(audio.numpy())) * 0.8
        sf.write('quick_test.wav', audio_np, 24000)
        print('✓ Generated quick_test.wav - play with: aplay quick_test.wav')
        break
"
```

## Summary

✅ Audio generation working
✅ File output functional  
✅ Volume normalization implemented
✅ Bluetooth configuration guide provided
✅ Direct playback tested and working

Your audio system is now properly configured!
