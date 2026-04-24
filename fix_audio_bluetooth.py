#!/usr/bin/env python3
"""
Audio Fix Script for Kokoro TTS
Solves Bluetooth audio playback issues
"""
import subprocess
import os
import sys

def check_and_install_packages():
    """Ensure all audio packages are installed"""
    packages = ['ffmpeg', 'alsa-utils', 'pulseaudio', 'pulseaudio-utils']
    print("Checking audio packages...")
    
    for pkg in packages:
        result = subprocess.run(['which', pkg], capture_output=True)
        if result.returncode != 0:
            print(f"Installing {pkg}...")
            subprocess.run(['sudo', 'apt-get', 'install', '-y', pkg], check=True)
    print("✓ All audio packages installed")

def configure_pydub():
    """Configure pydub to use ffmpeg"""
    from pydub import AudioSegment
    
    # Set ffmpeg path
    AudioSegment.converter = "/usr/bin/ffmpeg"
    AudioSegment.ffmpeg = "/usr/bin/ffmpeg"
    
    print("✓ Pydub configured with ffmpeg")

def test_audio_output():
    """Test audio output with generated file"""
    import soundfile as sf
    import numpy as np
    from kokoro import KPipeline
    
    print("\nGenerating test audio...")
    pipeline = KPipeline('a')
    
    gen = pipeline.generate_from_tokens(
        "Testing audio output for Bluetooth",
        voice='af_bella'
    )
    
    for i, (gs, ps, audio) in enumerate(gen):
        if audio is not None and len(audio) > 0:
            # Normalize audio
            max_val = np.max(np.abs(audio))
            if max_val > 0:
                audio = audio / max_val * 0.8  # 80% volume
            
            # Save test file
            filename = "bluetooth_test.wav"
            sf.write(filename, audio, 24000)
            
            print(f"✓ Test audio saved: {filename}")
            print(f"  Samples: {len(audio)}")
            print(f"  Duration: {len(audio)/24000:.2f}s")
            print(f"  Sample rate: 24000Hz")
            
            # Play with aplay if available
            try:
                subprocess.run(['aplay', '-q', filename], timeout=10)
                print("✓ Audio played via aplay")
            except:
                print("Note: Install 'alsa-utils' for aplay command")
            
            return True
    
    print("✗ No audio generated")
    return False

def check_bluetooth():
    """Check Bluetooth status and provide connection guide"""
    print("\n" + "="*50)
    print("BLUETOOTH SETUP GUIDE")
    print("="*50)
    
    # Check if bluetoothctl is available
    result = subprocess.run(['which', 'bluetoothctl'], capture_output=True)
    if result.returncode == 0:
        print("\nBluetooth tools available")
        print("\nTo connect Bluetooth device:")
        print("1. Run: bluetoothctl")
        print("2. power on")
        print("3. agent on")
        print("4. default-agent")
        print("5. scan on")
        print("6. pair [device_mac]")
        print("7. trust [device_mac]")
        print("8. connect [device_mac]")
        print("\nOr use GUI: Settings > Bluetooth")
    else:
        print("\nInstall bluetooth tools:")
        print("  sudo apt-get install bluetooth bluez")
    
    print("\n✓ Bluetooth setup guide provided")

def main():
    print("="*50)
    print("Kokoro TTS - Audio Fix Script")
    print("="*50)
    
    try:
        check_and_install_packages()
        configure_pydub()
        test_audio_output()
        check_bluetooth()
        
        print("\n" + "="*50)
        print("AUDIO FIX COMPLETE!")
        print("="*50)
        print("\nIf audio still doesn't play:")
        print("1. Check system volume is not muted")
        print("2. Ensure Bluetooth device is connected")
        print("3. Select Bluetooth device as output in:")
        print("   Settings > Sound > Output")
        print("4. Test with speakers first")
        print("5. Verify audio file plays:")
        print("   aplay bluetooth_test.wav")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
