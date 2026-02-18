"""
Performance tuning and benchmarking utilities.

Use this to test search quality and speed on your documents.
"""

import json
import time
import statistics
from typing import List, Dict
import requests

def run_benchmark(base_url: str, queries: List[str], num_runs: int = 3) -> Dict:
    """Run performance benchmark on multiple queries."""
    
    results = {
        "queries": len(queries),
        "runs": num_runs,
        "latencies": [],
        "total_time": 0
    }
    
    print(f"\n{'='*60}")
    print(f"Benchmark: {len(queries)} queries × {num_runs} runs")
    print(f"{'='*60}\n")
    
    total_start = time.time()
    
    for run_num in range(num_runs):
        print(f"Run {run_num + 1}/{num_runs}")
        
        for query in queries:
            try:
                start = time.time()
                resp = requests.post(
                    f"{base_url}/search",
                    json={
                        "query": query,
                        "k": 12,
                        "rerank": True,
                        "rerankK": 7
                    },
                    timeout=30
                )
                latency = (time.time() - start) * 1000
                
                if resp.status_code == 200:
                    results["latencies"].append(latency)
                    print(f"  ✓ '{query[:40]}...' {latency:.0f}ms")
                else:
                    print(f"  ✗ '{query[:40]}...' Error {resp.status_code}")
                    
            except Exception as e:
                print(f"  ✗ '{query[:40]}...' {str(e)[:40]}")
    
    total_time = time.time() - total_start
    results["total_time"] = total_time
    
    # Stats
    if results["latencies"]:
        results["stats"] = {
            "mean": statistics.mean(results["latencies"]),
            "median": statistics.median(results["latencies"]),
            "min": min(results["latencies"]),
            "max": max(results["latencies"]),
            "stdev": statistics.stdev(results["latencies"]) if len(results["latencies"]) > 1 else 0
        }
    
    print(f"\n{'='*60}")
    print("Results:")
    print(f"{'='*60}")
    print(f"Total time: {total_time:.1f}s")
    print(f"Requests: {len(results['latencies'])}")
    
    if results.get("stats"):
        stats = results["stats"]
        print(f"Average latency: {stats['mean']:.0f}ms")
        print(f"Median latency: {stats['median']:.0f}ms")
        print(f"Min/Max: {stats['min']:.0f}ms / {stats['max']:.0f}ms")
        print(f"Std dev: {stats['stdev']:.1f}ms")
    
    print(f"{'='*60}\n")
    
    return results

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Benchmark semantic search API")
    parser.add_argument("--url", default="http://localhost:8000", help="API base URL")
    parser.add_argument("--runs", type=int, default=3, help="Number of benchmark runs")
    
    args = parser.parse_args()
    
    # Example queries
    queries = [
        "artificial intelligence",
        "climate change",
        "cryptocurrency",
        "renewable energy",
        "healthcare technology",
        "space exploration",
        "cybersecurity threats",
        "electric vehicles"
    ]
    
    run_benchmark(args.url, queries, args.runs)

if __name__ == "__main__":
    main()
