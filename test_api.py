"""
Test script for the semantic search API.

Usage:
    python test_api.py --url http://localhost:8000
"""

import argparse
import json
from typing import Dict, List
import requests

def test_health(base_url: str) -> bool:
    """Test health endpoint."""
    try:
        resp = requests.get(f"{base_url}/health", timeout=5)
        resp.raise_for_status()
        data = resp.json()
        print("✓ Health check passed")
        print(f"  Documents loaded: {data.get('documents_loaded', 0)}")
        print(f"  Index size: {data.get('index_size', 0)}")
        return True
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return False

def test_search(base_url: str, query: str, k: int = 12, rerank: bool = True) -> Dict:
    """Test search endpoint."""
    try:
        payload = {
            "query": query,
            "k": k,
            "rerank": rerank,
            "rerankK": 7
        }
        resp = requests.post(
            f"{base_url}/search",
            json=payload,
            timeout=30
        )
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"✗ Search failed: {e}")
        return None

def format_result(result: Dict) -> str:
    """Format a single search result."""
    content = result.get("content", "")
    if len(content) > 200:
        content = content[:200] + "..."
    return f"""
  ID: {result['id']}
  Score: {result['score']}
  Source: {result['metadata'].get('source', 'unknown')}
  Content: {content}
"""

def main():
    parser = argparse.ArgumentParser(description="Test semantic search API")
    parser.add_argument(
        "--url",
        type=str,
        default="http://localhost:8000",
        help="Base URL of the API"
    )
    parser.add_argument(
        "--query",
        type=str,
        default="What are the latest developments in artificial intelligence?",
        help="Search query"
    )

    args = parser.parse_args()

    print(f"\n{'='*60}")
    print(f"Testing Semantic Search API")
    print(f"URL: {args.url}")
    print(f"{'='*60}\n")

    # Test health
    print("1. Health Check")
    if not test_health(args.url):
        print("\nServer not responding. Start it with: python app.py")
        return

    # Test search
    print("\n2. Search Test")
    print(f"Query: {args.query}")
    result = test_search(args.url, args.query)

    if result:
        print(f"\nResults (reranked: {result.get('reranked', False)})")
        print(f"Metrics: {result.get('metrics', {})}\n")

        for i, res in enumerate(result.get("results", []), 1):
            print(f"{i}. {format_result(res)}")

        # Test without re-ranking
        print("\n3. Search Test (Vector-Only, No Re-ranking)")
        result_vec = test_search(args.url, args.query, rerank=False)
        if result_vec:
            print(f"\nResults (reranked: {result_vec.get('reranked', False)})")
            for i, res in enumerate(result_vec.get("results", [])[:3], 1):
                print(f"{i}. ID: {res['id']}, Score: {res['score']}")

    print(f"\n{'='*60}")
    print("✓ Test Complete")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
