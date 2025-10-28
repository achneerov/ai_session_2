#!/bin/bash

echo "================================"
echo "Emotion-Aware Voice Chat Setup"
echo "================================"
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✓ Found $PYTHON_VERSION"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate
echo "✓ Virtual environment created"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created (update with your API keys)"
else
    echo "✓ .env file already exists"
fi
echo ""

echo "================================"
echo "Setup Complete! 🎉"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Update .env with your API keys:"
echo "   - ANTHROPIC_API_KEY from https://console.anthropic.com/"
echo "   - ELEVEN_LABS_API_KEY from https://elevenlabs.io/ (optional)"
echo ""
echo "2. Start the backend server:"
echo "   source venv/bin/activate"
echo "   python backend.py"
echo ""
echo "3. In another terminal, serve the frontend:"
echo "   python -m http.server 8000"
echo ""
echo "4. Open http://localhost:8000/index.html in your browser"
echo ""
