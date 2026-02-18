"""
Deployment helper script.
Simplified commands for different deployment targets.
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd):
    """Run a shell command."""
    print(f"$ {cmd}")
    result = subprocess.run(cmd, shell=True)
    return result.returncode == 0

def check_env_file():
    """Verify .env file exists and has keys."""
    env_file = Path(".env")
    if not env_file.exists():
        print("✗ .env file not found")
        print("  Run: cp .env.example .env")
        print("  Then edit .env with your API keys")
        return False
    
    content = env_file.read_text()
    if "sk-" not in content and "api_" not in content:
        print("✗ .env file doesn't look configured")
        print("  Edit .env with your actual API keys")
        return False
    
    print("✓ .env file found")
    return True

def main():
    print("\n" + "="*60)
    print("Semantic Search API - Deployment Helper")
    print("="*60 + "\n")

    # Check prerequisites
    print("Checking prerequisites...")
    if not check_env_file():
        sys.exit(1)
    
    if not Path("documents.json").exists():
        print("✗ documents.json not found")
        print("  Run: python ingest_documents.py --source documents_raw")
        sys.exit(1)
    
    print("✓ documents.json found\n")

    # Menu
    print("Deployment options:\n")
    print("1. Local test (http://localhost:8000)")
    print("2. ngrok tunnel (for grading)")
    print("3. Render.com (cloud deployment)")
    print("4. Railway.app (cloud deployment)")
    
    choice = input("\nSelect option (1-4): ").strip()

    if choice == "1":
        print("\n" + "="*60)
        print("Starting local API...")
        print("="*60)
        print("\nAPI will be available at: http://localhost:8000")
        print("Test with: python test_api.py")
        print("Docs at: http://localhost:8000/docs\n")
        run_command("python app.py")

    elif choice == "2":
        print("\n" + "="*60)
        print("ngrok Setup")
        print("="*60)
        print("\n1. Download ngrok from: https://ngrok.com/download")
        print("2. Sign up at: https://ngrok.com")
        print("3. Add auth token: ngrok config add-authtoken <your-token>")
        print("\n4. Start API in one terminal:")
        print("   python app.py")
        print("\n5. Start ngrok in another terminal:")
        print("   ngrok http 8000")
        print("\n6. Copy the HTTPS URL → submit to grader")
        print("\n" + "="*60 + "\n")
        input("Press Enter once ngrok is running...")

    elif choice == "3":
        print("\n" + "="*60)
        print("Render.com Deployment")
        print("="*60)
        print("\nSteps:")
        print("1. Push this code to GitHub")
        print("2. Go to https://render.com")
        print("3. Click 'New +' → 'Web Service'")
        print("4. Connect your GitHub repo")
        print("5. Build command: pip install -r requirements.txt")
        print("6. Start command: python app.py")
        print("7. Add environment variables:")
        print("   - OPENAI_API_KEY=sk-...")
        print("   - COHERE_API_KEY=...")
        print("8. Deploy and get your URL")
        print("\n" + "="*60 + "\n")

    elif choice == "4":
        print("\n" + "="*60)
        print("Railway.app Deployment")
        print("="*60)
        print("\nSteps:")
        print("1. Push this code to GitHub")
        print("2. Go to https://railway.app")
        print("3. Click 'New Project' → 'Deploy from GitHub'")
        print("4. Select your repo")
        print("5. Add environment variables:")
        print("   - OPENAI_API_KEY=sk-...")
        print("   - COHERE_API_KEY=...")
        print("6. Deploy and get your URL")
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
