#!/bin/bash

# Navigate to your project directory
cd /home/mounika/sample_flask || {
  echo "Project directory not found!"
  exit 1
}

# Pull the latest code from the master branch
echo "Pulling latest code from Git..."
git pull origin master

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Restart the Flask app (adjust this based on your setup)
echo "Restarting Flask app..."
# sudo systemctl restart flask-app.service
systemctl --user restart flask-app.service


echo "Deployment complete!"
