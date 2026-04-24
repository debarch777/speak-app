#!/usr/bin/env python3
"""Test audio output and Bluetooth functionality"""
import subprocess
import os
import sys

def test_ffmpeg():
    """Test ffmpeg installation"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ ffmpeg is installed and working")
            return True
    except Exception as e:
        print(f"✗ ffmpeg error: {e}")
        return False

def test_audio_generation():
    """Test audio file generation"""
    try:
        from kokoro import KPipeline
        import soundfile as sf
        
        pipeline = KPipeline('a')  # American English
        text = "Test audio generation"
        
        # Generate audio using the correct method
        gen = pipeline.generate_from_tokens(text, voice='af_bella')
        count = 0
        for gs, ps, audio in gen:
            if audio is not None and len(audio) > 0:
                count += 1
                print(f"✓ Generated segment {count}: {len(audio)} samples, probability {ps}")
        
        if count > 0:
            print(f"✓ Audio generation successful ({count} segments)")
            return True
        else:
            print("✗ No audio generated")
            return False
            
    except Exception as e:
        print(f"✗ Audio generation error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_file_output():
    """Test WAV file generation"""
    try:
        from kokoro import KPipeline
        import soundfile as sf
        import os
        
        pipeline = KPipeline('a')  # American English
        text = "Test file output"
        
        # Generate and save audio
        gen = pipeline.generate_from_tokens(text, voice='af_bella')
        for i, (gs, ps, audio) in enumerate(gen):
            if audio is not None and len(audio) > 0:
                filename = f"test_output_{i}.wav"
                sf.write(filename, audio, 24000)
                
                # Verify file
                if os.path.exists(filename):
                    info = sf.info(filename)
                    print(f"✓ File saved: {filename}")
                    print(f"  Duration: {info.frames/info.samplerate:.2f}s")
                    print(f"  Sample rate: {info.samplerate}Hz")
                    print(f"  Channels: {info.channels}")
                    
                    # Check if file has content
                    if info.frames > 0:
                        print(f"✓ File contains audio data")
                        os.remove(filename)  # Clean up
                        return True
                else:
                    print(f"✗ File not created: {filename}")
                    return False
        
        print("✗ No audio to save")
        return False
        
    except Exception as e:
        print(f"✗ File output error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("="*50)
    print("Kokoro TTS Audio Output Test")
    print("="*50)
    
    results = []
    
    # Test ffmpeg
    print("\n1. Testing ffmpeg...")
    results.append(("ffmpeg", test_ffmpeg()))
    
    # Test audio generation
    print("\n2. Testing audio generation...")
    results.append(("Audio Generation", test_audio_generation()))
    
    # Test file output
    print("\n3. Testing file output...")
    results.append(("File Output", test_file_output()))
    
    # Summary
    print("\n" + "="*50)
    print("Test Summary:")
    print("="*50)
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {name}")
    
    all_passed = all(passed for _, passed in results)
    if all_passed:
        print("\n✓ All tests passed!")
        print("\nIf audio still doesn't play via Bluetooth:")
        print("1. Check system audio settings")
        print("2. Ensure Bluetooth device is connected")
        print("3. Verify output is selected in system tray")
        print("4. Test with speakers first, then Bluetooth")
    else:
        print("\n✗ Some tests failed")
        sys.exit(1)
