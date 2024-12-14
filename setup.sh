#!/bin/bash

# Ensure the script is executed with bash
echo "Setting up the environment..."

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Download nltk 'punkt' tokenizer
echo "Downloading NLTK data (punkt)..."
python -m nltk.downloader punkt

# (Optional) Set up spaCy language model
echo "Setting up spaCy language model..."
python -m spacy download en_core_web_sm

echo "Setup complete!"
