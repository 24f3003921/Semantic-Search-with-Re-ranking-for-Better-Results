#!/usr/bin/env python3
"""
Interactive Endpoint Submission Helper
Gets your deployed URL and formats it for submission
"""

import sys
import json
from pathlib import Path

def main():
    print("\n" + "="*70)
    print("  SEMANTIC SEARCH API - ENDPOINT SUBMISSION WIZARD")
    print("="*70 + "\n")
    
    print("Step 1: Do you have a deployed service running?")
    print("  a) YES - I have a URL from Render/Railway/Fly")
    print("  b) NO - I need to deploy first")
    print()
    
    choice = input("Enter (a) or (b): ").strip().lower()
    
    if choice == 'a':
        print("\n" + "="*70)
        print("GREAT! Enter your deployed URL")
        print("="*70)
        print("\nExamples:")
        print("  - https://my-service.onrender.com")
        print("  - https://my-project.up.railway.app")
        print("  - https://my-app.fly.dev")
        print()
        
        url = input("Enter your URL (without /search): ").strip()
        
        if not url:
            print("❌ URL cannot be empty!")
            return
        
        if not url.startswith("http"):
            url = "https://" + url
        
        # Remove trailing slash
        url = url.rstrip("/")
        
        print("\n" + "="*70)
        print("✅ YOUR SUBMISSION ENDPOINT")
        print("="*70)
        print(f"\nPOST {url}/search\n")
        
        print("Full endpoint for grader:")
        print(f"  {url}/search\n")
        
        print("Test it with curl:")
        print(f"  curl -X POST \"{url}/search\" \\")
        print(f"    -H \"Content-Type: application/json\" \\")
        print(f"    -d '{{\"query\":\"test\",\"k\":12,\"rerankK\":7}}'\n")
        
        print("Check health:")
        print(f"  curl {url}/health\n")
        
        print("Interactive docs:")
        print(f"  {url}/docs\n")
        
        endpoint_data = {
            "url": url,
            "search_endpoint": f"{url}/search",
            "health_endpoint": f"{url}/health",
            "docs_endpoint": f"{url}/docs"
        }
        
        # Save to file
        save_path = Path("submitted_endpoint.json")
        save_path.write_text(json.dumps(endpoint_data, indent=2))
        print(f"✅ Saved to: {save_path}\n")
        
        print("="*70)
        print("READY TO SUBMIT!")
        print("="*70)
        print(f"\nSubmit this to grader: {url}/search\n")
        
    elif choice == 'b':
        print("\n" + "="*70)
        print("  DEPLOY IN 5 MINUTES")
        print("="*70)
        
        print("\n🚀 OPTION 1: Render.com (RECOMMENDED)")
        print("-" * 70)
        print("""
1. Create GitHub account: https://github.com
2. Create new repo: https://github.com/new
3. Push this folder to it:
   git init
   git add .
   git commit -m "Semantic search API"
   git remote add origin https://github.com/YOUR_USERNAME/semantic-search-api
   git push -u origin main

4. Go to: https://render.com
5. Sign up (free)
6. Click: New → Web Service
7. Connect your GitHub repo
8. Settings:
   Build Command:    pip install -r requirements.txt
   Start Command:    python app.py
   
9. Environment Variables:
   OPENAI_API_KEY=sk-your-actual-key
   COHERE_API_KEY=your-cohere-key

10. Click: Create Web Service
11. Wait 2-3 minutes for deployment
12. Your URL appears at the top: https://your-service-name.onrender.com""")
        
        print("\n" + "="*70)
        print("🚂 OPTION 2: Railway.app (Alternative)")
        print("-" * 70)
        print("""
1. Same GitHub push as above
2. Go to: https://railway.app
3. Sign up (free tier with credits)
4. Create new project
5. Deploy from GitHub
6. Add environment variables
7. Deploy
8. Get URL from dashboard""")
        
        print("\n" + "="*70)
        print("☁️  OPTION 3: Fly.io (Production)")
        print("-" * 70)
        print("""
1. Install Fly CLI: https://fly.io/docs/getting-started/installing-flyctl/
2. fly auth login
3. fly launch
4. fly secrets set OPENAI_API_KEY=sk-...
5. fly secrets set COHERE_API_KEY=...
6. fly deploy
7. Get URL from output""")
        
        print("\n" + "="*70)
        print("NEXT STEPS")
        print("="*70)
        print("""
1. Choose ONE deployment option above (Render recommended)
2. Follow the steps
3. Once deployed, your URL appears on the dashboard
4. Run this script again and enter your URL
5. I'll format it for submission
""")
    else:
        print("❌ Invalid choice!")
        return 1
    
    print("="*70)
    print("\n✅ DONE!\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
