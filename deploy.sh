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

# Activate pyenv virtualenv if available
echo "Activating pyenv virtualenv..."
if command -v pyenv >/dev/null 2>&1 && pyenv versions | grep -q "flask-env"; then
  export PATH="$HOME/.pyenv/bin:$PATH"
  eval "$(pyenv init --path)"
  eval "$(pyenv init -)"
  eval "$(pyenv virtualenv-init -)"
  pyenv activate flask-env
else
  echo "❌ pyenv virtualenv 'flask-env' not found. Falling back to local venv..."

  # Activate local virtual environment
  if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
  else
    echo "❌ Local virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
  fi
fi

# Install/update dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Restart the Flask app
echo "Restarting Flask app..."
systemctl --user restart sample_flask.service || {
  echo "❌ Failed to restart sample_flask.service. Is it created and enabled?"
  exit 1
}

echo "✅ Deployment complete!"
