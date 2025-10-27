# Audio Transcriber

A simple, lightweight web-based audio transcription app using OpenAI's Whisper model locally.

## Features

- Real-time waveform visualization during recording
- Play/Pause recording controls
- Clear recording functionality
- Local Whisper transcription (no internet required)
- Editable transcription text
- Copy to clipboard functionality
- Clean grayscale web interface

## Installation

1. Install dependencies:

```bash
uv sync
```

2. Run the app:

```bash
uv run python main.py
```

3. Open your browser to: http://localhost:5555

## Usage

1. Click the ▶ button to start recording
2. Click ⏸ to stop recording
3. Click "Transcribe" to convert audio to text
4. Edit the transcription text as needed
5. Click "Copy" to copy text to clipboard
6. Click × to clear the current recording

## Requirements

- Python 3.13+
- Microphone access
- Web browser
- ~1GB disk space for Whisper model download (first run)

## Dependencies

- openai-whisper
- sounddevice
- numpy
- flask
- flask-cors
