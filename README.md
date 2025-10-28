A web-based audio transcription app using OpenAI's Whisper model locally.

<img width="781" height="841" alt="image" src="https://github.com/user-attachments/assets/09cb9896-5d64-4e25-b24b-a782a8d30b69" />


## What it does

Records audio through your microphone and converts it to text using OpenAI's Whisper AI model running on your computer. No internet required after the initial model download.

## How to run

1. Install dependencies:

```bash
uv sync
```

2. Start the app:

```bash
uv run python main.py
```

3. Open http://localhost:5555 in your browser

## Requirements

- Python 3.13+
- Microphone access
- ~1GB disk space for Whisper model download (first run)
