#!/bin/bash

set -e  # Exit immediately if a command fails

# Navigate to your project directory
echo "Navigating to project directory..."
cd /home/mounika/sample_flask || {
  echo "❌ Project directory not found!"
  exit 1
}

# Pull the latest code from the main branch
echo "Pulling latest code from Git..."
git pull origin main

# Activate virtual environment
echo "Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
  source venv/bin/activate
else
  echo "❌ Virtual environment not found. Creating one..."
  python3 -m venv venv
  source venv/bin/activate
fi

# Install/update dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Restart the Flask app
echo "Restarting Flask app..."
systemctl --user restart flask-app.service || {
  echo "❌ Failed to restart flask-app.service. Is it created and enabled?"
  exit 1
}

echo "✅ Deployment complete!"
