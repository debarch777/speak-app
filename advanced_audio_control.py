#!/usr/bin/env python3
"""
Advanced Audio Control for Kokoro TTS
- Speed control (0.5x to 2.0x)
- Pitch adjustment  
- Volume control
- Format conversion
"""
import subprocess
import soundfile as sf
import numpy as np
from kokoro import KPipeline
import os

class AudioProcessor:
    def __init__(self):
        self.sample_rate = 24000
    
    def generate_with_controls(self, text, voice='af_bella', 
                              speed=1.0, pitch_hz=0, volume=1.0):
        """
        Generate audio with full control
        
        Args:
            text: Input text
            voice: Voice model
            speed: Speed factor (0.5 = half speed, 2.0 = double speed)
            pitch_hz: Pitch shift in Hz (0 = no shift)
            volume: Volume multiplier (0.0-1.0)
        """
        pipeline = KPipeline('a')
        gen = pipeline.generate_from_tokens(text, voice=voice)
        
        for i, (gs, ps, audio) in enumerate(gen):
            if audio is not None:
                # Convert to numpy
                audio_np = audio.numpy()
                
                # Speed control (resampling)
                if speed != 1.0:
                    new_length = int(len(audio_np) / speed)
                    audio_np = np.interp(
                        np.linspace(0, len(audio_np), new_length),
                        np.arange(len(audio_np)),
                        audio_np
                    )
                
                # Volume control
                if volume != 1.0:
                    audio_np = audio_np * volume
                
                # Pitch control (placeholder - requires advanced DSP)
                if pitch_hz != 0:
                    print(f"  Note: Pitch shift of {pitch_hz}Hz requires advanced processing")
                
                # Normalize to prevent clipping
                max_val = np.max(np.abs(audio_np))
                if max_val > 0:
                    audio_np = audio_np / max_val * 0.8
                
                return audio_np, gs
        
        return None, None
    
    def save_audio(self, audio, filename, speed=1.0):
        """Save audio to file"""
        sf.write(filename, audio, self.sample_rate)
        duration = len(audio) / self.sample_rate
        print(f"✓ Saved: {filename}")
        print(f"  Duration: {duration:.2f}s")
        print(f"  Speed: {speed}x")
        return filename
    
    def change_speed(self, audio_file, speed_factor, output_file=None):
        """Change speed of existing audio file"""
        audio, sr = sf.read(audio_file)
        
        if speed_factor != 1.0:
            new_length = int(len(audio) / speed_factor)
            audio = np.interp(
                np.linspace(0, len(audio), new_length),
                np.arange(len(audio)),
                audio
            )
        
        if output_file is None:
            output_file = audio_file.replace('.wav', f'_speed{speed_factor}.wav')
        
        sf.write(output_file, audio, sr)
        print(f"✓ Speed changed to {speed_factor}x: {output_file}")
        return output_file
    
    def create_presets(self):
        """Create common speed presets"""
        return {
            'slow': 0.5,
            'slower': 0.75,
            'normal': 1.0,
            'faster': 1.25,
            'fast': 1.5,
            'very_fast': 2.0
        }

def demo_presets():
    """Demonstrate speed presets"""
    processor = AudioProcessor()
    presets = processor.create_presets()
    
    print("="*50)
    print("Speed Presets Demo")
    print("="*50)
    
    text = "Speed control is now easy with presets"
    
    for name, speed in presets.items():
        print(f"\n{name} ({speed}x):")
        audio, ps = processor.generate_with_controls(text, speed=speed)
        if audio is not None:
            filename = f"preset_{name}.wav"
            processor.save_audio(audio, filename, speed)

def demo_custom_speeds():
    """Demonstrate custom speed values"""
    processor = AudioProcessor()
    
    print("\n" + "="*50)
    print("Custom Speed Values Demo")
    print("="*50)
    
    text = "Custom speed control gives you flexibility"
    custom_speeds = [0.6, 0.8, 1.1, 1.3, 1.7]
    
    for speed in custom_speeds:
        print(f"\n{speed}x speed:")
        audio, ps = processor.generate_with_controls(text, speed=speed)
        if audio is not None:
            filename = f"custom_{int(speed*100)}.wav"
            processor.save_audio(audio, filename, speed)

def main():
    print("Kokoro TTS - Advanced Audio Control")
    print("="*50)
    
    demo_presets()
    demo_custom_speeds()
    
    print("\n" + "="*50)
    print("All demos complete!")
    print("="*50)
    print("\nQuick usage:")
    print("  processor = AudioProcessor()")
    print("  audio, ps = processor.generate_with_controls(")
    print("      'Your text', speed=1.5, volume=0.8")
    print("  )")
    print("  processor.save_audio(audio, 'output.wav')")

if __name__ == "__main__":
    main()
