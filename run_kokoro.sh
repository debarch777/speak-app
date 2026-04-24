#!/bin/bash
# Kokoro TTS Launcher Script
# Fixes audio issues and provides multiple launch methods

cd /home/sourabh/Kokoro-Local-Gui

# Fix audio configuration if needed
if ! command -v ffmpeg &> /dev/null; then
    echo "Installing ffmpeg for audio processing..."
    sudo apt-get install -y ffmpeg
fi

# Set audio converter for pydub
export PYDUB_CONVERTER_PATH="/usr/bin/ffmpeg"

# Launch the application
exec python main.py "$@"
