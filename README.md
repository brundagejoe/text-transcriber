A web-based audio transcription app using OpenAI's Whisper model locally.

<img width="814" height="845" alt="image" src="https://github.com/user-attachments/assets/20bd214f-5e6d-48ae-b179-56c1d60d21af" />


## What it does

Records audio through your microphone and converts it to text using OpenAI's Whisper AI model running on your computer. No internet required after the initial model download.

## How to run

1. Install dependencies:

```bash
uv sync
```

2. Start the app:

```bash
uv run main.py
```

3. Open http://localhost:5555 in your browser

## Requirements

- Python 3.13+
- Microphone access
- ~1GB disk space for Whisper model download (first run)
