#!/bin/bash

# AI-Enhanced Software Effort Estimation API - Setup and Test Script

echo "AI-Enhanced Software Effort Estimation API Setup"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is required but not installed."
    exit 1
fi

echo "[OK] Python 3 found"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check if installation was successful
if [ $? -eq 0 ]; then
    echo "[OK] Dependencies installed successfully"
else
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi

# Start the API server in background
echo "Starting API server..."
python app.py &
API_PID=$!

# Wait for server to start
echo "Waiting for server to initialize..."
sleep 5

# Test if server is running
if curl -s http://localhost:5000/ > /dev/null; then
    echo "[OK] API server is running on http://localhost:5000"
else
    echo "[ERROR] Failed to start API server"
    kill $API_PID 2>/dev/null
    exit 1
fi

# Run tests
echo "Running API tests..."
python test_examples.py

echo ""
echo "Setup completed successfully!"
echo "API Documentation: Check README.md"
echo "API URL: http://localhost:5000"
echo "To stop the server, run: kill $API_PID"

# Keep the script running to maintain the server
echo "Press Ctrl+C to stop the server..."
wait $API_PID