#!/bin/bash

echo "🚀 JIRA AI Classifier Setup"
echo "============================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first:"
    echo "   Windows/Mac: https://docker.com/products/docker-desktop"
    echo "   Linux: https://docs.docker.com/engine/install/"
    exit 1
fi

echo "✅ Docker is installed"

# Check if .env file exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ Created .env file. Please edit it with your credentials."
fi

# Create necessary directories
mkdir -p data outputs logs

echo "✅ Setup complete!"
echo ""
echo "🎯 Next steps:"
echo "1. Edit the .env file with your JIRA and AI API credentials"
echo "2. Run: docker-compose up"
echo ""
echo "💡 Quick commands:"
echo "   docker-compose up          # Run the classifier"
echo "   docker-compose run --rm jira-classifier python main.py --help"
echo "   docker-compose down        # Stop the containers"