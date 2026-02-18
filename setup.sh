#!/bin/bash
# Quick setup script for Linux/Mac

set -e

echo "=================================="
echo "Semantic Search API - Quick Setup"
echo "=================================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Install Python 3.9+"
    exit 1
fi

echo "✓ Python found: $(python3 --version)"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Edit .env with your API keys:"
    echo "   - OPENAI_API_KEY"
    echo "   - COHERE_API_KEY"
fi

# Check for documents
if [ ! -f documents.json ]; then
    echo ""
    echo "⚠️  documents.json not found"
    echo "Please run: python ingest_documents.py --source <documents_dir>"
fi

echo ""
echo "=================================="
echo "✓ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env with your API keys"
echo "2. Run: python ingest_documents.py --source documents_raw"
echo "3. Run: python app.py"
echo "4. Test: python test_api.py"
echo "=================================="
