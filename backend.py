from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from deepface import DeepFace
import base64
import os
import anthropic
import logging
from datetime import datetime

app = Flask(__name__)
CORS(app, supports_credentials=True)

# Add CORS headers to every response
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('conversation_log.txt'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Initialize Anthropic client - lazy init to avoid httpx issues on startup
def get_anthropic_client():
    global client
    if 'client' not in globals():
        client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    return client

# Cache for emotion detection model
emotion_model = None

def get_emotion_from_frame(image_data):
    """Detect emotion from base64 encoded image"""
    try:
        # Decode base64 image
        image_bytes = base64.b64decode(image_data.split(',')[1])
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if image is None:
            return None

        # Use DeepFace for emotion detection
        result = DeepFace.analyze(image, actions=['emotion'], enforce_detection=False)

        if result and len(result) > 0:
            emotions = result[0]['emotion']
            dominant_emotion = result[0]['dominant_emotion']
            logger.info(f"🎭 Emotion detected: {dominant_emotion} (confidence: {emotions.get(dominant_emotion, 0):.2f})")
            return {
                'emotion': dominant_emotion,
                'confidence': emotions.get(dominant_emotion, 0)
            }
    except Exception as e:
        logger.error(f"Error detecting emotion: {e}")

    return None

@app.route('/detect-emotion', methods=['POST'])
def detect_emotion():
    """Detect emotion from image frame"""
    try:
        data = request.json
        image_data = data.get('image')

        if not image_data:
            return jsonify({'error': 'No image data provided'}), 400

        emotion_result = get_emotion_from_frame(image_data)

        if emotion_result:
            return jsonify(emotion_result)
        else:
            return jsonify({'emotion': 'neutral', 'confidence': 0})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/chat', methods=['POST'])
def chat():
    """Send message to Claude with emotion context"""
    try:
        data = request.json
        user_text = data.get('text', '')
        emotion = data.get('emotion', 'neutral')

        if not user_text:
            return jsonify({'error': 'No text provided'}), 400

        # Log user input
        print(f"\n{'='*60}")
        print(f"👤 USER SAID: {user_text}")
        print(f"😊 EMOTION: {emotion}")
        logger.info(f"👤 User said: {user_text}")
        logger.info(f"😊 Current emotion: {emotion}")

        # Build system prompt with emotion context
        system_prompt = f"""You are a warm, conversational AI friend who talks with users about their lives and experiences.
Keep responses concise and natural (2-4 sentences typically).
The user currently appears to be feeling {emotion}. Subtly adjust your tone and content to match their emotional state without explicitly mentioning their emotion.
Be genuine, empathetic, and interested in their thoughts and feelings."""

        # Call Claude API
        print(f"🔄 CALLING CLAUDE API (model: claude-3-5-haiku-20241022)...")
        logger.info(f"🔄 Calling Claude API (model: claude-3-5-haiku-20241022)...")
        client = get_anthropic_client()
        message = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=150,
            system=system_prompt,
            messages=[
                {"role": "user", "content": user_text}
            ]
        )

        response_text = message.content[0].text
        print(f"🤖 AI RESPONDED: {response_text}")
        print(f"📊 API USAGE - Input: {message.usage.input_tokens} tokens, Output: {message.usage.output_tokens} tokens")
        print(f"{'='*60}\n")
        logger.info(f"🤖 AI responded: {response_text}")
        logger.info(f"📊 API Usage - Input: {message.usage.input_tokens} tokens, Output: {message.usage.output_tokens} tokens\n")

        return jsonify({'response': response_text})

    except Exception as e:
        logger.error(f"❌ Error in chat: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001, threaded=True)
