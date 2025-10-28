# Setup Checklist

Track your progress getting the application up and running.

## Prerequisites

- [ ] Python 3.8+ installed (`python3 --version`)
- [ ] Webcam connected and working
- [ ] Microphone connected and working
- [ ] Modern browser (Chrome, Edge, or Safari)
- [ ] Internet connection

## Setup Phase

- [ ] Clone/navigate to project directory
- [ ] Read `START_HERE.md` (5 min)
- [ ] Get Anthropic API key from https://console.anthropic.com/
- [ ] Run `./setup.sh` (2-3 min)
- [ ] Create `.env` file with API key
- [ ] Verify `.env` has valid `ANTHROPIC_API_KEY`

## Starting the Application

- [ ] Terminal 1: `source venv/bin/activate` 
- [ ] Terminal 1: `python backend.py` (should show "Running on http://127.0.0.1:5000")
- [ ] Terminal 2: `python -m http.server 8000` (should show "Serving HTTP on...")
- [ ] Open browser: `http://localhost:8000/index.html`
- [ ] Verify page loads without errors (check console with F12)

## First Conversation

- [ ] Click **Start** button
- [ ] Grant camera permission when prompted
- [ ] Grant microphone permission when prompted
- [ ] See webcam feed in video container
- [ ] Status changes to "Listening..."
- [ ] Speak clearly: "Hello, how are you?"
- [ ] Watch browser console for transcript (F12)
- [ ] Wait for emotion detection (2-5 seconds)
- [ ] Wait for AI response (1-3 seconds)
- [ ] Hear AI speak response back
- [ ] Click **Stop** button
- [ ] Verify status changes to "Ready to start"

## Testing Phase

### Test Different Emotions

- [ ] Smile and say "I'm really happy!"
- [ ] Watch emotion display show "happy"
- [ ] Notice AI responds with positive tone

- [ ] Frown and say "I'm feeling sad today"
- [ ] Watch emotion display show "sad"
- [ ] Notice AI responds with empathy

- [ ] Make angry expression and say "This is frustrating"
- [ ] Watch emotion display show "angry"
- [ ] Notice AI responds with understanding

### Test Multiple Turns

- [ ] Have a 5-turn conversation with the AI
- [ ] Verify each response makes sense
- [ ] Verify AI maintains conversational style
- [ ] Verify emotion influences responses

### Test Error Handling

- [ ] Stop Flask server while app is running
- [ ] Try to send a message
- [ ] Verify error displays gracefully
- [ ] Restart Flask server
- [ ] Verify app works again

## Documentation Phase

- [ ] Read `PROJECT_SUMMARY.md` (10 min)
- [ ] Read `README.md` (15 min)
- [ ] Read `ARCHITECTURE.md` (20 min, if interested)
- [ ] Review `TESTING.md` (10 min, if interested)
- [ ] Understand how emotion detection works
- [ ] Understand how Claude API integration works

## Customization Phase (Optional)

- [ ] Customize system prompt in `backend.py` (line 45)
- [ ] Change UI colors in `index.html` (CSS section)
- [ ] Adjust emotion detection interval (index.html, line 120)
- [ ] Adjust response token limit (backend.py, line 46)
- [ ] Test customizations

## Advanced Phase (Optional)

- [ ] Set up Eleven Labs API key (optional for better voices)
- [ ] Review `elevenlabs_integration.py`
- [ ] Consider adding conversation history display
- [ ] Consider adding emotion graphing
- [ ] Research cloud deployment options

## Verification Checklist

- [ ] ✅ Application starts without errors
- [ ] ✅ Webcam access works
- [ ] ✅ Microphone access works
- [ ] ✅ Speech recognition transcribes text
- [ ] ✅ Emotion detection shows emotions
- [ ] ✅ Claude API returns responses
- [ ] ✅ Text-to-speech plays audio
- [ ] ✅ Multiple conversations work
- [ ] ✅ Stop/Start controls work
- [ ] ✅ No console errors
- [ ] ✅ Error handling is graceful

## Success Criteria

You're ready to use the app when:
- [ ] All Prerequisites are checked
- [ ] All Setup Phase items are checked
- [ ] All Starting items are checked
- [ ] First Conversation succeeds
- [ ] All Verification items are checked

## Documentation

If you get stuck:
1. Check browser console (F12) for JavaScript errors
2. Check Flask server output for Python errors
3. Review QUICKSTART.md for common issues
4. Review TESTING.md troubleshooting section
5. Review README.md troubleshooting section

## Performance Expectations

Typical timings:
- Speech recognition: 2-5 seconds after you stop talking
- Emotion detection: 1-2 seconds (every 2 seconds)
- Claude API response: 1-3 seconds
- Text-to-speech: 1-4 seconds
- **Total per turn: 5-14 seconds**

This is normal! Emotion detection intentionally waits for clearer expressions.

## Next Steps After Setup

1. ✅ Have your first conversation
2. 📚 Read the documentation
3. 🎨 Customize the UI (optional)
4. 📖 Understand the code (optional)
5. 🚀 Consider deploying (optional)

---

**Status**: Start here after reading `START_HERE.md`

**Time to complete**: 15-30 minutes (first conversation after setup)

**Questions?** Refer to the documentation files!
