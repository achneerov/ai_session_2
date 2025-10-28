# Testing Guide

## Pre-Flight Checklist

Before running the application, verify you have:

- [ ] Python 3.8+ installed
- [ ] Webcam connected and working
- [ ] Microphone connected and working
- [ ] Chrome, Edge, or Safari browser (for Web Speech API)
- [ ] Anthropic API key from https://console.anthropic.com/
- [ ] Good lighting for emotion detection
- [ ] `.env` file with valid `ANTHROPIC_API_KEY`

## Backend Testing

### 1. Test Flask Server Startup

```bash
source venv/bin/activate
python backend.py
```

**Expected Output:**
```
 * Serving Flask app 'backend'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### 2. Test Emotion Detection Endpoint

In another terminal:

```bash
curl -X POST http://localhost:5000/detect-emotion \
  -H "Content-Type: application/json" \
  -d '{"image":"data:image/jpeg;base64,..."}'
```

**Expected Response:**
```json
{
  "emotion": "neutral",
  "confidence": 0.85
}
```

Or without a real image:
```json
{
  "emotion": "neutral",
  "confidence": 0
}
```

### 3. Test Chat Endpoint

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello, how are you?","emotion":"happy"}'
```

**Expected Response:**
```json
{
  "response": "I'm doing great, thanks for asking! I'm here and ready to chat about whatever's on your mind."
}
```

## Frontend Testing

### 1. Browser Console

Open browser DevTools (F12) and check for errors:

```javascript
// Test Web Speech API support
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
console.log(SpeechRecognition ? "✓ Speech API available" : "✗ Speech API not available");

// Test getUserMedia
navigator.mediaDevices.getUserMedia({ video: true, audio: true })
  .then(() => console.log("✓ Media access available"))
  .catch(e => console.log("✗ Media access error:", e.message));
```

### 2. Start Button Test

1. Click "Start" button
2. Check for permission prompts
3. Verify webcam feed appears
4. Check status changes to "Listening..."

**Success Indicators:**
- ✓ Video feed shows in container
- ✓ Status shows "Listening..."
- ✓ Emotion display appears
- ✓ Stop button becomes enabled

### 3. Microphone Test

1. Click Start
2. Grant microphone permission
3. Speak clearly: "Hello, I'm testing the microphone"
4. Check browser console for transcript

**Success Indicators:**
- ✓ Audio being captured (browser indicator shows)
- ✓ Transcript appears in console
- ✓ API request sent to backend

### 4. Full Conversation Test

**Test Scenario 1: Happy Conversation**
1. Click Start, grant permissions
2. Speak: "I just got some great news!"
3. Wait for emotion detection (should be "happy")
4. AI should respond with positive tone
5. Verify AI speaks response
6. Click Stop

**Test Scenario 2: Sad Conversation**
1. Click Start, grant permissions
2. Speak: "I've been feeling really down lately"
3. Wait for emotion detection (should be "sad")
4. AI should respond with empathetic tone
5. Verify AI speaks response
6. Click Stop

**Test Scenario 3: Neutral Conversation**
1. Click Start, grant permissions
2. Speak: "What time is it?"
3. AI should respond neutrally
4. Click Stop

## Network Testing

### 1. Check CORS

Open browser console and verify no CORS errors:

```
✓ No "Access to XMLHttpRequest blocked by CORS policy" errors
```

### 2. API Latency

Time each request in browser DevTools Network tab:

| Request | Expected | Actual |
|---------|----------|--------|
| /detect-emotion | <2 sec | ___ |
| /chat | <3 sec | ___ |

### 3. Connection Loss Handling

1. Stop Flask server while app is running
2. Try to send message
3. Check error handling in status display

**Expected:** Graceful error message, not crash

## Performance Testing

### 1. Memory Usage

Monitor browser DevTools Performance tab:

```
Initial load: ~50-100 MB
After 5 conversations: <150 MB (no memory leaks)
```

### 2. CPU Usage

During normal conversation:

```
Emotion detection: 10-20% CPU spike
Claude API call: <5% CPU
Speech synthesis: 5-10% CPU
```

### 3. Response Times

Measure end-to-end latency:

```javascript
// Run in browser console
const start = performance.now();
// Speak something, watch until AI responds
const end = performance.now();
console.log(`Total time: ${(end - start).toFixed(1)}ms`);
```

**Target:** 5-15 seconds per conversation turn

## Edge Cases

### 1. No Internet Connection

1. Disconnect internet
2. Click Start
3. Try to chat

**Expected:** Error message in status, graceful handling

### 2. No Microphone Permission

1. Deny microphone on permission prompt
2. Try to start

**Expected:** Error message, "Listening..." doesn't appear

### 3. No Camera Permission

1. Deny camera on permission prompt
2. Click Start

**Expected:** Error message about camera access

### 4. Invalid API Key

1. Put wrong API key in `.env`
2. Try to chat

**Expected:** Error response from backend, status shows error

### 5. Poor Lighting

1. Dim lights in room
2. Watch emotion detection

**Expected:** May show "neutral" or fail to detect faces

### 6. Back-to-Back Requests

1. Speak multiple times quickly
2. Don't wait for responses

**Expected:** Requests queued appropriately, no data loss

## Emotion Detection Testing

### 1. Test Each Emotion

Make different facial expressions and verify detection:

| Emotion | Test Method | Expected |
|---------|------------|----------|
| Happy | Smile naturally | happy |
| Sad | Frown, look down | sad |
| Angry | Furrow brow, scowl | angry |
| Neutral | Relaxed expression | neutral |
| Surprised | Wide eyes, open mouth | surprise |
| Disgusted | Wrinkled nose | disgust |
| Afraid | Wide eyes, tensed | fear |

### 2. Confidence Scoring

Check that emotions have confidence scores:

```json
{
  "emotion": "happy",
  "confidence": 0.92
}
```

Higher confidence = better detection

### 3. Detection Frequency

Verify emotion checks happen every 2 seconds:

```javascript
// In browser console, watch emotion display
// Should update every 2 seconds even without speaking
```

## Claude API Testing

### 1. Test Response Quality

Send various prompts and verify quality:

```
Input: "I'm excited about my new job!"
Expected: Enthusiastic, positive tone response

Input: "I'm really struggling right now"
Expected: Empathetic, supportive response

Input: "I just had a funny experience"
Expected: Light, conversational response
```

### 2. Test Context Awareness

Verify emotion affects response tone:

```
Same text: "I got a new job"
With happy emotion: Enthusiastic response
With sad emotion: More measured response
```

## Stress Testing

### 1. Long Session

1. Start conversation
2. Have 10+ exchanges with AI
3. Monitor for memory leaks, slowdowns

**Expected:** Consistent performance throughout

### 2. Rapid Requests

1. Speak multiple times quickly
2. Don't wait for responses to finish

**Expected:** Graceful handling, no errors

### 3. Large Responses

1. Ask open-ended questions
2. Monitor response handling

**Expected:** Text-to-speech handles longer text (capped at 150 tokens anyway)

## Browser Compatibility Testing

Test on these browsers:

| Browser | Speech API | getUserMedia | Canvas | Status |
|---------|------------|-------------|--------|--------|
| Chrome 120+ | ✓ | ✓ | ✓ | Supported |
| Safari 17+ | ✓ | ✓ | ✓ | Supported |
| Edge 120+ | ✓ | ✓ | ✓ | Supported |
| Firefox 122+ | ~ | ✓ | ✓ | Limited |
| Mobile Safari | ~ | ✓ | ✓ | Partial |

## Debugging Tips

### Enable Verbose Logging

Add to `backend.py`:
```python
app.logger.setLevel(logging.DEBUG)
```

### Check Browser Console

Always check for JavaScript errors:
```
F12 → Console tab → Look for red errors
```

### Check Network Requests

Monitor API calls:
```
F12 → Network tab → Check POST requests to /detect-emotion and /chat
```

### Enable Flask Debug Mode

Already enabled by default. Check for stack traces if errors occur.

### Test with curl

```bash
# Test backend without frontend
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"text":"test","emotion":"neutral"}'
```

## Success Criteria

✓ All pre-flight checks pass
✓ Backend server starts without errors
✓ Frontend loads without JavaScript errors
✓ Microphone and camera permissions granted
✓ At least one full conversation completes successfully
✓ Emotion detection shows reasonable emotions
✓ AI responses are coherent and contextual
✓ Speech synthesis plays without errors
✓ No memory leaks over 10+ conversation turns
✓ Graceful error handling for network failures

If all criteria met: **Ready for production use!** 🎉

## Reporting Issues

If you encounter problems:

1. Check this Testing Guide
2. Review the Troubleshooting section in README.md
3. Check browser console for errors
4. Check Flask server logs
5. Verify `.env` has correct API key
6. Try with a different browser
7. Restart both server and browser

Good luck! 🚀
