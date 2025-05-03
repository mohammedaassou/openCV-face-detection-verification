#!/bin/bash

# Step 1: Create virtual environment
python -m venv venv

# Step 2: Activate the virtual environment
source venv/bin/activate  # On Windows Git Bash, this works. On native CMD, use venv\Scripts\activate.bat

# Step 3: Install dlib from local wheel
pip install ./dlib/dlib-19.22.1-cp39-cp39-win_amd64.whl

# Step 4: Install dependencies from requirements.txt
pip install -r requirements.txt

echo "✅ Environment setup complete."
