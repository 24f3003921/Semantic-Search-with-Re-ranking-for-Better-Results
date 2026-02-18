#!/usr/bin/env python3
"""
Quick deployment helper for semantic search API.
Supports: ngrok, Render, Railway, Fly.io
"""

import subprocess
import sys
import os
import platform
from pathlib import Path

def check_api_keys():
    """Check if API keys are configured."""
    env_file = Path(".env")
    if not env_file.exists():
        return False, "No .env file found"
    
    content = env_file.read_text()
    has_openai = "sk-" in content and "sk-your-api-key-here" not in content
    
    return has_openai, content

def deploy_with_ngrok():
    """Deploy using ngrok (fastest for local testing)."""
    print("\n" + "="*70)
    print("🚀 NGROK DEPLOYMENT (Instant Public URL)")
    print("="*70)
    
    print("""
STEP 1: Install ngrok (if not already installed)
  
  Option A - Download:
    https://ngrok.com/download
    
  Option B - Windows (Chocolatey):
    choco install ngrok
    
  Option C - Windows (winget):
    winget install ngrok

STEP 2: Create ngrok account (free)
  - Go to: https://ngrok.com
  - Sign up (takes 30 seconds)
  - Copy your auth token

STEP 3: Authenticate ngrok
  In Terminal:
    ngrok config add-authtoken YOUR_AUTH_TOKEN_HERE

STEP 4: Start ngrok tunnel (in a NEW terminal)
  
  ngrok http 8001
  
  You should see:
  ┌─────────────────────────────────────────────┐
  │ Forwarding    https://abc123.ngrok.io  →    │
  │              http://localhost:8001          │
  └─────────────────────────────────────────────┘

STEP 5: Your public endpoint is ready!
  
  Example endpoint:
    https://abc123.ngrok.io/search
    
  • API docs:     https://abc123.ngrok.io/docs
  • Health check: https://abc123.ngrok.io/health
  • Search:       https://abc123.ngrok.io/search (POST)

STEP 6: Test your public endpoint
  
  curl -X POST "https://abc123.ngrok.io/search" \\
    -H "Content-Type: application/json" \\
    -d '{
      "query": "artificial intelligence",
      "k": 12,
      "rerank": true,
      "rerankK": 7
    }'

⚠️  IMPORTANT: Restart the API if you update .env
  - Stop current server (Ctrl+C)
  - Update API keys in .env
  - Run: python app.py
  - ngrok will re-tunnel the new instance
""")
    
if __name__ == "__main__":
    print(f"\n{'='*70}")
    print(f"  Semantic Search API - Deployment Guide")
    print(f"{'='*70}\n")
    
    # Check API keys
    has_keys, env_content = check_api_keys()
    
    if not has_keys:
        print("⚠️  API KEYS NOT CONFIGURED")
        print("\nYou need to update .env with real API keys:")
        print("  1. Get OPENAI_API_KEY from: https://platform.openai.com/api-keys")
        print("  2. Get COHERE_API_KEY from: https://dashboard.cohere.com/api-keys")
        print("\nEdit .env file, then restart the API.")
        print("\n✅ For now: ngrok will expose your API (good for testing)")
    else:
        print("✅ API keys configured!")
    
    # Show deployment options
    print("\n" + "="*70)
    print("DEPLOYMENT OPTIONS")
    print("="*70)
    print("""
1. 🚀 NGROK (Fastest - 2 minutes)
   - Instant public URL
   - Good for testing/grading
   - Free tier: 2 hours per session
   → Use this if you want a URL in the next 5 minutes

2. ☁️ RENDER (Easiest cloud - 5 minutes)
   - Permanent free tier
   - Auto-deploy from GitHub
   - Perfect for assignment submission
   → Use this if you need a persistent URL

3. ☁️ RAILWAY (Fast cloud - 5 minutes)
   - Free tier with credits
   - Easy GitHub integration
   - Good alternative to Render

4. ☁️ FLY.IO (Performance cloud - 10 minutes)
   - Very fast deployment
   - Free tier available
   - Best for production
""")
    
    # Ask user
    choice = input("Choose deployment method (1-4, or 'quit'): ").strip().lower()
    
    if choice == '1' or choice.startswith('ngrok'):
        deploy_with_ngrok()
    elif choice == '2' or choice.startswith('render'):
        print(deploy_render_instructions())
    elif choice == '3' or choice.startswith('railway'):
        print(deploy_railway_instructions())
    elif choice == 'quit':
        print("Goodbye!")
        sys.exit(0)
    else:
        print("Starting with ngrok instructions...")
        deploy_with_ngrok()

def deploy_render_instructions():
    return """
🌐 RENDER.COM DEPLOYMENT
========================

Step 1: Push code to GitHub
  - Create a GitHub repo: https://github.com/new
  - Push your semantic-search-api folder
  - Make sure .env is in .gitignore

Step 2: Create Render service
  - Go to https://render.com
  - Click "New +" → "Web Service"
  - Connect your GitHub repo
  - Select the repository branch

Step 3: Configure build
  Build Command:    pip install -r requirements.txt
  Start Command:    python app.py

Step 4: Add environment variables
  OPENAI_API_KEY=sk-...
  COHERE_API_KEY=...
  PORT=10000

Step 5: Deploy
  - Click "Create Web Service"
  - Wait 2-3 minutes for deployment
  - Your URL: https://your-service-name.onrender.com

Your endpoints:
  POST  https://your-service-name.onrender.com/search
  GET   https://your-service-name.onrender.com/health
  GET   https://your-service-name.onrender.com/docs
"""

def deploy_railway_instructions():
    return """
🚂 RAILWAY.APP DEPLOYMENT
===========================

Step 1: Push code to GitHub (same as Render)

Step 2: Create Railway project
  - Go to https://railway.app
  - Click "Create New Project"
  - Select "Deploy from GitHub"
  - Select your repository

Step 3: Add environment variables
  OPENAI_API_KEY=sk-...
  COHERE_API_KEY=...

Step 4: Deploy
  - Click "Deploy"
  - Railway builds and deploys automatically
  - Get your URL from project settings

Your endpoints:
  POST  https://your-project.up.railway.app/search
  GET   https://your-project.up.railway.app/health
  GET   https://your-project.up.railway.app/docs
"""
