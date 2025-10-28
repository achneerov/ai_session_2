# Quick Start Guide

Get up and running in 5 minutes.

## Prerequisites

- Python 3.8+
- Webcam
- Microphone
- [Anthropic API key](https://console.anthropic.com/) (free tier available)

## Setup (2 minutes)

### 1. Run the setup script

```bash
./setup.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Create a `.env` file for configuration

### 2. Add your API key

Edit `.env` and add your Anthropic API key:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Get it from: https://console.anthropic.com/

## Run (1 minute)

### Terminal 1: Start the backend

```bash
source venv/bin/activate
python backend.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Terminal 2: Serve the frontend

```bash
python -m http.server 8000
```

You should see:
```
Serving HTTP on 0.0.0.0 port 8000
```

## Use (2 minutes)

1. Open http://localhost:8000/index.html in your browser
2. Click **Start**
3. Grant camera & microphone permissions
4. **Speak** naturally about your life
5. **Listen** to the AI respond
6. Click **Stop** to end the session

## What's Happening

```
You speak
    ↓
Browser transcribes your speech
    ↓
Webcam detects your emotion (every 2 seconds)
    ↓
Sends text + emotion to Flask backend
    ↓
Backend sends to Claude Haiku API
    ↓
Claude generates an emotion-aware response
    ↓
Browser speaks the response back
    ↓
AI listens for your next message...
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Cannot connect to Flask" | Make sure `python backend.py` is running |
| "Camera access denied" | Check browser permissions, restart if needed |
| "No speech recognition" | Use Chrome, Edge, or Safari |
| "ANTHROPIC_API_KEY not found" | Make sure `.env` file exists and has your key |

## Next Steps

- Read the [full README.md](README.md) for detailed docs
- Check out the [Eleven Labs integration](elevenlabs_integration.py) for better voice quality
- Customize the UI in `index.html`
- Modify the system prompt in `backend.py` to change AI behavior

## Tips for Best Results

- ✓ Good lighting for emotion detection
- ✓ Speak clearly for better transcription
- ✓ Face the camera for facial emotion detection
- ✓ Use a quiet environment for audio clarity

Enjoy your emotion-aware AI conversation! 🎉
