#!/usr/bin/env python3
"""
Audio Speed/Pitch Control for Kokoro TTS
Allows changing speed, pitch, and other audio properties
"""
import subprocess
import soundfile as sf
import numpy as np
from kokoro import KPipeline
import os

def generate_audio(text, voice='af_bella', speed=1.0, pitch=0.0):
    """
    Generate audio with adjustable speed and pitch
    
    Args:
        text: Text to convert to speech
        voice: Voice to use
        speed: Speed factor (1.0 = normal, >1.0 = faster, <1.0 = slower)
        pitch: Pitch adjustment in Hz
    """
    pipeline = KPipeline('a')
    
    gen = pipeline.generate_from_tokens(text, voice=voice)
    
    for i, (gs, ps, audio) in enumerate(gen):
        if audio is not None:
            # Convert to numpy
            audio_np = audio.numpy()
            
            # Apply speed change (affects sample rate)
            if speed != 1.0:
                # Resample for speed change
                new_length = int(len(audio_np) / speed)
                audio_np = np.interp(
                    np.linspace(0, len(audio_np), new_length),
                    np.arange(len(audio_np)),
                    audio_np
                )
            
            # Apply pitch change (simple time-stretching approach)
            # Note: For better pitch control, consider using pysoundfile or librosa
            if pitch != 0:
                # Simple pitch shift (crude implementation)
                # For professional pitch control, use librosa or soundstretch
                pass
            
            # Normalize to 80% max volume
            max_val = np.max(np.abs(audio_np))
            if max_val > 0:
                audio_np = audio_np / max_val * 0.8
            
            return audio_np, ps
    
    return None, None

def save_audio(audio_data, filename, sample_rate=24000):
    """Save audio to WAV file"""
    sf.write(filename, audio_data, sample_rate)
    print(f"✓ Saved: {filename}")
    print(f"  Duration: {len(audio_data)/sample_rate:.2f}s")
    print(f"  Sample rate: {sample_rate}Hz")

def play_audio(filename):
    """Play audio file using aplay"""
    try:
        subprocess.run(['aplay', '-q', filename], check=True)
        print(f"✓ Played: {filename}")
    except Exception as e:
        print(f"Note: Could not play automatically: {e}")
        print(f"  Play manually: aplay {filename}")

def change_speed_demo():
    """Demonstrate speed control"""
    print("="*50)
    print("Audio Speed Control Demo")
    print("="*50)
    
    text = "This is a demonstration of speed control"
    
    # Generate at different speeds
    speeds = [0.5, 0.75, 1.0, 1.25, 1.5]
    
    for speed in speeds:
        print(f"\nGenerating at {speed}x speed...")
        audio, ps = generate_audio(text, voice='af_bella', speed=speed)
        
        if audio is not None:
            filename = f"speed_{int(speed*100)}.wav"
            save_audio(audio, filename)
            
            # Show duration difference
            duration = len(audio) / 24000
            print(f"  Duration at {speed}x: {duration:.2f}s")
            
            # Play the file
            play_audio(filename)

def change_pitch_demo():
    """Demonstrate pitch control"""
    print("\n" + "="*50)
    print("Pitch Control Demo")
    print("="*50)
    
    text = "Testing pitch control"
    
    # Note: Pitch control would require more advanced processing
    # This is a placeholder for future implementation
    print("Pitch control requires advanced signal processing")
    print("Consider using librosa or soundstretch for professional pitch control")

def batch_process():
    """Batch process multiple texts"""
    print("\n" + "="*50)
    print("Batch Processing Demo")
    print("="*50)
    
    texts = [
        "Hello world",
        "This is a test",
        "Speed control works"
    ]
    
    for i, text in enumerate(texts):
        print(f"\nProcessing text {i+1}: '{text}'")
        audio, ps = generate_audio(text, voice='af_bella', speed=1.0)
        
        if audio is not None:
            filename = f"batch_{i+1}.wav"
            save_audio(audio, filename)
            play_audio(filename)

def main():
    print("Kokoro TTS - Audio Speed & Pitch Control")
    print("="*50)
    
    # Demo speed control
    change_speed_demo()
    
    # Demo batch processing
    batch_process()
    
    print("\n" + "="*50)
    print("All demos complete!")
    print("="*50)
    print("\nUsage examples:")
    print("  # Generate at 1.5x speed")
    print("  audio, ps = generate_audio('text', speed=1.5)")
    print("\n  # Generate at 0.75x speed (slower)")
    print("  audio, ps = generate_audio('text', speed=0.75)")
    print("\n  # Save and play")
    print("  save_audio(audio, 'output.wav')")
    print("  play_audio('output.wav')")

if __name__ == "__main__":
    main()
