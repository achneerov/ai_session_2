# Emotion-Aware Voice Conversational AI

A web-based voice conversation application that talks with users about life while subtly adapting responses based on real-time facial emotion detection.

## Architecture

- **Frontend**: Web browser (HTML/CSS/JavaScript)
- **Backend**: Python Flask server
- **APIs**: Anthropic Claude Haiku + Eleven Labs TTS (optional)
- **Emotion Detection**: Local DeepFace model running on backend

## Features

- **Voice Conversation**: Bidirectional voice interaction with AI
- **Emotion Detection**: Real-time facial emotion detection every 2 seconds
- **Adaptive Responses**: AI subtly adjusts tone based on detected emotions
- **Session-Based**: Each start/stop session is independent
- **Barebones UI**: Simple, clean interface with essential controls only

## Project Structure

```
ai_session_2/
├── backend.py           # Flask server with emotion detection & Claude API
├── index.html          # Frontend web application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
└── README.md          # This file
```

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Then add your API keys:

```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
ELEVEN_LABS_API_KEY=your_eleven_labs_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
```

Get your API keys from:
- **Anthropic API**: https://console.anthropic.com/
- **Eleven Labs API** (optional for TTS): https://elevenlabs.io/

### 3. Run the Backend Server

```bash
python backend.py
```

The Flask server will start on `http://localhost:5000`

### 4. Open the Frontend

Open `index.html` in your web browser. You can:
- Double-click the file, or
- Serve it with a local web server:

```bash
# Using Python 3
python -m http.server 8000

# Then visit http://localhost:8000/index.html
```

## Usage

1. **Click Start**: Grant camera and microphone permissions when prompted
2. **Speak**: Talk naturally about your life and experiences
3. **Listen**: The AI will respond with voice using Web Speech Synthesis
4. **Emotion Detection**: Facial emotion is detected every 2 seconds in the background
5. **Click Stop**: End the conversation session

## How It Works

### Flow Diagram

```
User speaks
    ↓
Speech-to-text (Web Speech API)
    ↓
Send text + detected emotion to backend
    ↓
Backend sends to Claude Haiku API
    ↓
Claude responds with emotion-aware message
    ↓
Text-to-speech (Web Speech Synthesis or Eleven Labs)
    ↓
AI speaks response
    ↓
User hears and can respond (loop continues)
```

### Emotion Detection

- **Frequency**: Every 2 seconds
- **Model**: DeepFace (running locally on backend)
- **Emotions Detected**: Happy, Sad, Angry, Neutral, Surprise, Fear, Disgust
- **Return Value**: Primary emotion + confidence score

### API Integration

#### Claude Haiku
- **Model**: `claude-3-5-haiku-20241022`
- **Context**: Receives user text + detected emotion
- **Behavior**: Adjusts tone without explicitly mentioning emotions
- **Response Length**: Limited to 150 tokens (keeps responses concise)

#### Text-to-Speech
- **Primary**: Web Speech Synthesis API (built-in, no key needed)
- **Optional**: Eleven Labs API for better voice quality
- **Voice Style**: Conversational

## Requirements

- Modern web browser with:
  - Web Speech API support
  - getUserMedia API (webcam/mic access)
  - Canvas API
- Python 3.8+
- Webcam
- Microphone
- Internet connection (for API calls)

## Browser Compatibility

| Feature | Chrome | Firefox | Safari | Edge |
|---------|--------|---------|--------|------|
| Web Speech API | ✓ | ~ | ✓ | ✓ |
| getUserMedia | ✓ | ✓ | ✓ | ✓ |
| Canvas | ✓ | ✓ | ✓ | ✓ |

## Troubleshooting

### "Camera access denied"
- Check browser permissions for camera access
- Make sure you have a connected webcam

### "Speech recognition not supported"
- Use Chrome, Edge, or Safari
- Firefox has limited support

### "No response from backend"
- Make sure Flask server is running on port 5000
- Check CORS is enabled (Flask-CORS is installed)
- Verify ANTHROPIC_API_KEY is set

### "Emotion detection not working"
- Check that DeepFace model is downloaded (auto-downloads on first run)
- May take time on first emotion detection (model loading)
- Ensure adequate lighting for face detection

## Performance Considerations

- **Emotion Detection**: Every 2 seconds to avoid overload
- **API Calls**: Batched per user utterance
- **Response Time**: ~1-3 seconds for Claude response
- **Memory**: ~500MB for backend with DeepFace model loaded

## Security Notes

- **API Keys**: Never commit `.env` file with real keys
- **CORS**: Currently allows all origins (update in production)
- **Audio**: Processed locally in browser before sending to API
- **Video**: Never stored or sent to external services, only emotion metadata

## Future Enhancements

- [ ] Integrate Eleven Labs TTS for better voice quality
- [ ] Add conversation history display
- [ ] Multi-emotion detection (confidence scores for all emotions)
- [ ] Custom voice settings
- [ ] Support for different conversation topics/styles
- [ ] User preferences saving

## License

MIT

## Support

For issues or questions, check:
- Browser console for JavaScript errors
- Flask server logs for backend errors
- Verify all API keys are correctly set
