#!/bin/bash
# Audio Troubleshooting Script for Kokoro TTS

echo "=========================================="
echo "Kokoro TTS - Audio Troubleshooting"
echo "=========================================="
echo ""

# Check system audio devices
echo "1. System Audio Devices:"
echo "------------------------"
aplay -l 2>/dev/null || echo "No ALSA devices found"
pactl list sinks 2>/dev/null | grep -E "Name:|Mute:" | head -20 || echo "PulseAudio info not available"
echo ""

# Check Bluetooth status
echo "2. Bluetooth Status:"
echo "-------------------"
bluetoothctl show 2>/dev/null | grep -E "Powered:|Connected:" || echo "Bluetooth not available"
echo ""

# Test audio playback with speaker-test
echo "3. Speaker Test:"
echo "----------------"
if command -v speaker-test &> /dev/null; then
    echo "Running speaker test..."
    speaker-test -t wav -c 2 -l 1 2>/dev/null &
    TEST_PID=$!
    sleep 2
    kill $TEST_PID 2>/dev/null || true
    echo "✓ Speaker test completed (check speakers)"
else
    echo "Install speaker-test: sudo apt-get install alsa-utils"
fi
echo ""

# Check audio file that was generated
echo "4. Generated Audio File Test:"
echo "-----------------------------"
if [ -f "test_output_0.wav" ]; then
    echo "✓ Test file exists"
    soxi test_output_0.wav 2>/dev/null || ffprobe test_output_0.wav 2>/dev/null | grep -E "Duration|Sample_rate|Stream" || echo "Install sox or ffprobe for file info"
else
    echo "No test file found, generating one..."
    python -c "
from kokoro import KPipeline
import soundfile as sf
p = KPipeline('a')
gen = p.generate_from_tokens('test audio', voice='af_bella')
for i, (gs, ps, audio) in enumerate(gen):
    if audio is not None and len(audio) > 0:
        sf.write('test_audio.wav', audio, 24000)
        print(f'Generated test_audio.wav: {len(audio)} samples')
        break
" 2>&1 | grep -v "FutureWarning" | grep -v "pytree" | grep -v "DeprecationWarning" | grep -v "UserWarning" | grep -v "torch.nn" | grep -v "Module" | grep -v "apply" | grep -v "super" | grep -v "WeightNorm" | grep -v "WARNING" | grep -v "Defaulting"
fi
echo ""

# Check volume levels
echo "5. Volume Check:"
echo "----------------"
amixer sget Master 2>/dev/null || echo "Install alsa-utils for volume control"
echo ""

# Check if audio is being sent to correct output
echo "6. Audio Output Configuration:"
echo "------------------------------"
pactl list sinks 2>/dev/null | grep -A 10 "Active\|Mute" || echo "PulseAudio info not available"
echo ""

# Bluetooth audio routing test
echo "7. Bluetooth Audio Test:"
echo "------------------------"
echo "If Bluetooth is connected but no audio:"
echo "  1. Check system audio settings"
echo "  2. Ensure Bluetooth device is selected as output"
echo "  3. Try: Settings > Sound > Output > [Bluetooth Device]"
echo ""

# Generate test audio for Bluetooth testing
echo "8. Generate Test Audio for Bluetooth:"
echo "------------------------------------"
python -c "
from kokoro import KPipeline
import os
p = KPipeline('a')
gen = p.generate_from_tokens('Testing Bluetooth audio output', voice='af_bella')
for i, (gs, ps, audio) in enumerate(gen):
    if audio is not None and len(audio) > 0:
        # Save with high volume for testing
        import soundfile as sf
        import numpy as np
        audio_np = audio / np.max(np.abs(audio)) * 0.8  # Normalize
        sf.write('bluetooth_test.wav', audio_np, 24000)
        print(f'Test file created: bluetooth_test.wav')
        print('Play this file via: aplay bluetooth_test.wav or via GUI')
        break
" 2>&1 | grep -v "FutureWarning" | grep -v "pytree" | grep -v "DeprecationWarning" | grep -v "UserWarning" | grep -v "torch.nn" | grep -v "Module" | grep -v "apply" | grep -v "super" | grep -v "WeightNorm" | grep -v "WARNING" | grep -v "Defaulting"
echo ""

echo "=========================================="
echo "Troubleshooting Complete"
echo "=========================================="
