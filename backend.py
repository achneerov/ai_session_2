from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from deepface import DeepFace
import base64
import os
import anthropic

app = Flask(__name__)
CORS(app)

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
            return {
                'emotion': dominant_emotion,
                'confidence': emotions.get(dominant_emotion, 0)
            }
    except Exception as e:
        print(f"Error detecting emotion: {e}")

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

        # Build system prompt with emotion context
        system_prompt = f"""You are a warm, conversational AI friend who talks with users about their lives and experiences.
Keep responses concise and natural (2-4 sentences typically).
The user currently appears to be feeling {emotion}. Subtly adjust your tone and content to match their emotional state without explicitly mentioning their emotion.
Be genuine, empathetic, and interested in their thoughts and feelings."""

        # Call Claude API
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
        return jsonify({'response': response_text})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000, threaded=True)
