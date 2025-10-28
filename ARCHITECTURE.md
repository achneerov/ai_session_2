# Architecture Documentation

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     WEB BROWSER (Frontend)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  HTML/CSS/JavaScript (index.html)                               │
│  ├─ Web Speech API (Speech Recognition)                         │
│  ├─ getUserMedia API (Webcam/Mic Access)                        │
│  ├─ Canvas API (Frame Capture)                                  │
│  ├─ Fetch API (HTTP Communication)                              │
│  └─ Speech Synthesis (Text-to-Speech)                           │
│                                                                   │
└──────────────────┬──────────────────────┬───────────────────────┘
                   │ HTTP/JSON            │
                   ↓                      ↓
        ┌──────────────────────┐  ┌──────────────────────┐
        │  POST /detect-emotion │  │   POST /chat         │
        └──────────────────────┘  └──────────────────────┘
                   │                      │
                   ↓                      ↓
┌─────────────────────────────────────────────────────────────────┐
│              FLASK BACKEND SERVER (backend.py)                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Route: /detect-emotion                                          │
│  ├─ Receive: Base64 encoded JPEG image                           │
│  ├─ Process: DeepFace emotion detection                          │
│  └─ Return: {emotion: "happy", confidence: 0.95}                │
│                                                                   │
│  Route: /chat                                                     │
│  ├─ Receive: {text: "user speech", emotion: "happy"}            │
│  ├─ Build system prompt with emotion context                     │
│  ├─ Call Anthropic API                                           │
│  └─ Return: {response: "AI response text"}                       │
│                                                                   │
│  Dependencies:                                                    │
│  ├─ Flask (REST server)                                          │
│  ├─ Flask-CORS (Cross-origin requests)                           │
│  ├─ Anthropic SDK (Claude API)                                   │
│  ├─ DeepFace (Emotion detection)                                 │
│  ├─ OpenCV (Image processing)                                    │
│  └─ NumPy (Numerical operations)                                 │
│                                                                   │
└──────────┬──────────────────────────────────────────┬────────────┘
           │ HTTPS/JSON                              │
           ↓                                          ↓
    ┌──────────────────┐                    ┌──────────────────────┐
    │ Anthropic Claude │                    │ (Optional) Eleven     │
    │ Haiku API        │                    │ Labs TTS API          │
    │ (Required)       │                    │ (For better voices)   │
    └──────────────────┘                    └──────────────────────┘
```

## Data Flow Diagram

### Conversation Cycle

```
START SESSION
    ↓
┌───────────────────────────────────┐
│ User speaks into microphone        │
└───────────────┬─────────────────────┘
                ↓
        ┌──────────────────────┐
        │ Web Speech API       │
        │ Transcribes audio    │
        └──────┬───────────────┘
               ↓
        ┌──────────────────────┐
        │ Canvas captures      │
        │ video frame          │
        │ (every 2 seconds)    │
        └──────┬───────────────┘
               ↓
        ┌──────────────────────────────┐
        │ POST /detect-emotion         │
        │ Sends: Base64 image          │
        │ Receives: Current emotion    │
        └──────┬───────────────────────┘
               ↓
        ┌──────────────────────────────┐
        │ POST /chat                   │
        │ Sends: text + emotion        │
        │ Receives: AI response        │
        └──────┬───────────────────────┘
               ↓
        ┌──────────────────────────────┐
        │ Web Speech Synthesis         │
        │ Speaks AI response           │
        └──────┬───────────────────────┘
               ↓
   ┌────────────────────────────┐
   │ AI is speaking, user waits  │
   └────────────────┬────────────┘
                    ↓
        ┌──────────────────────┐
        │ Speech finished      │
        │ Back to listening    │
        └──────┬───────────────┘
               ↓
           LOOP CONTINUES UNTIL STOP CLICKED
```

## Component Details

### Frontend (index.html)

**Responsibilities:**
- Capture audio and video from user
- Transcribe user speech to text
- Send data to backend API
- Receive and play AI responses
- Display UI and status

**Key APIs Used:**
- `SpeechRecognition` - Continuous speech-to-text
- `getUserMedia()` - Camera and microphone access
- `Canvas` - Capture video frames for emotion detection
- `Fetch` - HTTP communication with backend
- `SpeechSynthesis` - Text-to-speech for responses

**State Management:**
```javascript
isListening      // Is speech recognition active?
currentEmotion   // Current detected emotion
mediaStream      // Active media stream
recognition     // SpeechRecognition instance
```

### Backend (backend.py)

**Route: POST /detect-emotion**

Request:
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

Response:
```json
{
  "emotion": "happy",
  "confidence": 0.95
}
```

**Route: POST /chat**

Request:
```json
{
  "text": "I'm really excited about my new project",
  "emotion": "happy"
}
```

Response:
```json
{
  "response": "That's wonderful! Tell me more about what makes you excited about it."
}
```

**Emotion Detection Pipeline:**
1. Decode base64 image
2. Load image with OpenCV
3. Detect faces with DeepFace
4. Classify emotion (7 basic emotions)
5. Return primary emotion + confidence

**Claude API Integration:**
- Model: `claude-3-5-haiku-20241022`
- Max tokens: 150 (keeps responses brief)
- System prompt: Includes emotion context
- User message: Contains user's spoken text

## Performance Characteristics

### Latency

| Operation | Time |
|-----------|------|
| Speech recognition (per phrase) | 2-5 sec |
| Emotion detection | 1-2 sec |
| Claude API call | 1-3 sec |
| Text-to-speech synthesis | 1-4 sec |
| **Total per turn** | **5-14 sec** |

### Memory Usage

| Component | Approx |
|-----------|--------|
| Browser frontend | 50-100 MB |
| Flask server | 200-300 MB |
| DeepFace model | 300-400 MB |
| **Total** | **550-800 MB** |

### API Call Costs

Using Claude Haiku with typical 2-minute conversation:

- **Prompt tokens per turn**: ~100-150
- **Completion tokens per turn**: ~50-100
- **Haiku pricing**: $0.80 per million input tokens, $4.00 per million output tokens
- **Estimated cost per hour**: ~$0.05-$0.10

## Security Considerations

### Data Handling

- **Video**: Never stored or sent to external services
- **Audio**: Processed locally in browser (transcription by Web Speech API)
- **API Keys**: Stored in `.env` file, never in version control
- **API Communication**: Uses HTTPS for external APIs, HTTP locally

### CORS Policy

Currently allows all origins (`CORS(app)`). For production:

```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["POST"],
        "allow_headers": ["Content-Type"]
    }
})
```

### Privacy

- No conversation history is stored
- Each session is independent
- Emotion data used only for context
- Can run entirely locally (except API calls)

## Scaling Considerations

### Single User (Current)
- Works fine on desktop/laptop
- Requires good internet for API calls
- GPU not needed (DeepFace uses CPU)

### Multiple Concurrent Users
- Would need process/thread management
- Consider using Gunicorn instead of Flask debug server
- Queue system for emotion detection (batch processing)
- Load balancing for API calls

### Optimizations for Production

1. **Emotion Detection Batch Processing**
   - Queue incoming frames
   - Process in batches on GPU
   - Cache results for fast responses

2. **API Call Optimization**
   - Connection pooling for Claude API
   - Response caching for common inputs
   - Request batching where possible

3. **Frontend Performance**
   - Lazy load video when needed
   - Reduce canvas capture resolution
   - Optimize audio streaming

## Optional Integrations

### Eleven Labs TTS (see elevenlabs_integration.py)

For better voice quality than Web Speech Synthesis:

```python
from elevenlabs import Client

client = Client(api_key="your-key")
audio = client.generate(
    text="AI response",
    voice="Rachel",  # Conversational voice
    model="eleven_monolingual_v1"
)
```

Benefits:
- More natural sounding voices
- Better emotion expression
- Customizable voice settings
- Multiple language support

### Alternative Emotion Models

- **FER2013 with TensorFlow.js**: Browser-based (faster, no backend needed)
- **Mediapipe**: Lightweight facial detection
- **FACS (Facial Action Coding System)**: More detailed micro-expressions

## Troubleshooting Guide

### Emotion Detection Fails

**Symptoms:** Always returns "neutral" emotion

**Causes:**
1. Poor lighting (dark room)
2. Face not visible to camera
3. DeepFace model not downloaded yet

**Solutions:**
- Improve lighting
- Position face clearly in frame
- Run backend once to download model (~300MB)

### API Calls Timeout

**Symptoms:** Long delay or error after sending message

**Causes:**
1. No internet connection
2. API key invalid
3. API service down

**Solutions:**
- Check internet connection
- Verify API key in `.env`
- Check https://status.anthropic.com/

### Speech Recognition Doesn't Work

**Symptoms:** Browser doesn't transcribe speech

**Causes:**
1. Browser doesn't support Web Speech API
2. Microphone not granted permission
3. No microphone connected

**Solutions:**
- Use Chrome, Edge, or Safari
- Check browser permissions
- Test microphone in system settings

## Future Architecture Changes

### Version 2.0 (Proposed)

- Message history display on frontend
- Per-session emotion graphs
- Selectable conversation topics
- Voice preference settings
- Conversation analytics

### Version 3.0 (Speculative)

- Persistent conversation memory (Redis)
- User profiles with history
- Multi-user support with WebSocket
- Custom fine-tuned emotion models
- Real-time emotion visualization
