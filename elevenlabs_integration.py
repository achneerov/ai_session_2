"""
Optional Eleven Labs TTS Integration
Run this if you have an Eleven Labs API key
"""

import os
import requests
from elevenlabs import Client
from elevenlabs.client import ElevenLabsClient

def init_elevenlabs_client():
    """Initialize Eleven Labs client"""
    api_key = os.getenv("ELEVEN_LABS_API_KEY")
    if not api_key:
        return None

    return ElevenLabsClient(api_key=api_key)

def get_available_voices(client):
    """Get list of available voices"""
    try:
        voices = client.voices.get_all()
        return voices
    except Exception as e:
        print(f"Error getting voices: {e}")
        return []

def synthesize_speech(text, voice_id="EXAVITQu4vr4xnSDxMaL", model_id="eleven_monolingual_v1"):
    """
    Synthesize speech using Eleven Labs API

    Args:
        text: Text to synthesize
        voice_id: ID of the voice to use (default: "EXAVITQu4vr4xnSDxMaL" - Rachel, conversational)
        model_id: Model to use (default: "eleven_monolingual_v1")

    Returns:
        Audio bytes or None if error
    """
    api_key = os.getenv("ELEVEN_LABS_API_KEY")
    if not api_key:
        print("ELEVEN_LABS_API_KEY not set")
        return None

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": model_id,
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            return response.content
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Error synthesizing speech: {e}")
        return None

# Voice IDs for conversational voices
CONVERSATIONAL_VOICES = {
    "Rachel": "EXAVITQu4vr4xnSDxMaL",
    "Bella": "EXAVITQu4vr4xnSDxMaL",
    "Adam": "pNIniy6ObHe4JQ7GZrxB",
}

if __name__ == "__main__":
    # Test Eleven Labs integration
    client = init_elevenlabs_client()
    if client:
        print("Eleven Labs client initialized")
        voices = get_available_voices(client)
        print(f"Available voices: {len(voices)}")
    else:
        print("Could not initialize Eleven Labs client (API key not set)")
