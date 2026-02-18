#!/usr/bin/env python3
"""
Script to test your public API endpoint.
Fill in YOUR_PUBLIC_URL below with your actual ngrok/Render/Railway/Fly URL.
"""

import requests
import json
import sys
from pathlib import Path

# ============ FILL THIS IN WITH YOUR ACTUAL URL ============
YOUR_PUBLIC_URL = "https://YOUR_PUBLIC_URL_HERE"  # e.g., https://abc123.ngrok-free.app
# ============================================================

def test_health(url: str) -> bool:
    """Test health endpoint."""
    try:
        resp = requests.get(f"{url}/health", timeout=10)
        print(f"✓ Health Check: {resp.status_code}")
        print(f"  Response: {resp.json()}\n")
        return resp.status_code == 200
    except Exception as e:
        print(f"✗ Health Check Failed: {e}\n")
        return False

def test_search(url: str, query: str) -> dict:
    """Test search endpoint."""
    try:
        payload = {
            "query": query,
            "k": 12,
            "rerank": True,
            "rerankK": 7
        }
        resp = requests.post(
            f"{url}/search",
            json=payload,
            timeout=30
        )
        print(f"✓ Search Query: '{query}'")
        print(f"  Status: {resp.status_code}")
        
        data = resp.json()
        results = data.get("results", [])
        
        print(f"  Results Found: {len(results)}")
        if results:
            print(f"  Top Result: {results[0]['content'][:100]}...")
            print(f"  Top Score: {results[0]['score']}")
        
        metrics = data.get("metrics", {})
        print(f"  Latency: {metrics.get('latency_ms', 'N/A')}ms")
        print(f"  Reranked: {data.get('reranked', False)}\n")
        
        return data
    except Exception as e:
        print(f"✗ Search Failed: {e}\n")
        return {}

def main():
    print("\n" + "="*70)
    print("PUBLIC API ENDPOINT TESTER")
    print("="*70 + "\n")
    
    # Check if user filled in the URL
    if YOUR_PUBLIC_URL == "https://YOUR_PUBLIC_URL_HERE":
        print("⚠️  ERROR: You need to fill in YOUR_PUBLIC_URL\n")
        print("Instructions:")
        print("1. Get your public URL from ngrok/Render/Railway/Fly")
        print("2. Edit this script and replace YOUR_PUBLIC_URL")
        print("3. Examples:")
        print("   - ngrok:   https://abc123.ngrok-free.app")
        print("   - Render:  https://my-service.onrender.com")
        print("   - Railway: https://my-app.up.railway.app")
        print("   - Fly:     https://my-app.fly.dev")
        print("\nThen run this script again.")
        sys.exit(1)
    
    print(f"Testing Endpoint: {YOUR_PUBLIC_URL}\n")
    
    # Test health
    print("1. HEALTH CHECK")
    print("-" * 70)
    if not test_health(YOUR_PUBLIC_URL):
        print("⚠️  Your API might not be running or URL is incorrect")
        print("Make sure your service is deployed and running\n")
        sys.exit(1)
    
    # Test searches
    queries = [
        "artificial intelligence",
        "climate change",
        "breaking news",
        "latest technology"
    ]
    
    print("2. SEARCH TESTS")
    print("-" * 70)
    for query in queries:
        test_search(YOUR_PUBLIC_URL, query)
    
    # Test API docs
    print("3. INTERACTIVE DOCUMENTATION")
    print("-" * 70)
    print(f"Visit: {YOUR_PUBLIC_URL}/docs")
    print("(Swagger UI for testing directly in browser)\n")
    
    print("="*70)
    print("✓ API Tests Complete!")
    print("="*70)
    print(f"\nYour public endpoint is ready:")
    print(f"  POST {YOUR_PUBLIC_URL}/search")
    print("\nSubmit this to the grader for evaluation.")

if __name__ == "__main__":
    main()
