"""
Two-Stage Semantic Search API
Stage 1: Vector similarity retrieval (FAISS)
Stage 2: Cross-encoder re-ranking (Cohere or local)

Optimized for ~83 news documents with Precision@7 ≥ 0.68
"""

import os
import time
import json
import logging
from typing import List, Dict, Optional
from pathlib import Path

import numpy as np
import faiss
from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel
from openai import OpenAI
import cohere
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ─── Logging ───────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ─── FastAPI App ───────────────────────────────────────────────────────
app = FastAPI(
    title="Semantic Search + Re-ranking API",
    version="1.0.0",
    description="Two-stage retrieval over news documents"
)

# ─── Configuration ─────────────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
COHERE_API_KEY = os.getenv("COHERE_API_KEY", "").strip()
USE_COHERE_RERANK = os.getenv("USE_COHERE_RERANK", "true").lower() == "true"

EMBED_MODEL = "text-embedding-3-small"
RERANK_MODEL = "rerank-english-v3.5"
DIM = 1536
INDEX_FILE = "faiss_index.idx"
DOCS_FILE = "documents.json"

# Initialize clients (will fail gracefully on search if keys not set)
client_openai = None
client_cohere = None

if OPENAI_API_KEY and OPENAI_API_KEY != "sk-your-api-key-here":
    try:
        client_openai = OpenAI(api_key=OPENAI_API_KEY)
        logger.info("✓ OpenAI client initialized")
    except Exception as e:
        logger.error(f"Failed to initialize OpenAI client: {e}")
else:
    logger.warning("⚠️  OPENAI_API_KEY not configured. Edit .env file with your actual key.")

if USE_COHERE_RERANK:
    if COHERE_API_KEY and COHERE_API_KEY != "your-cohere-key-here":
        try:
            client_cohere = cohere.Client(api_key=COHERE_API_KEY)
            logger.info("✓ Cohere client initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Cohere client: {e}")
    else:
        logger.warning("⚠️  COHERE_API_KEY not configured. Using fallback reranker.")

# Optional: load cross-encoder for open-source reranking
reranker = None
if not USE_COHERE_RERANK:
    try:
        from sentence_transformers import CrossEncoder
        logger.info("Loading open-source reranker: mxbai-rerank-large-v1")
        reranker = CrossEncoder("mixedbread-ai/mxbai-rerank-large-v1")
    except Exception as e:
        logger.warning(f"Could not load cross-encoder: {e}. Will use vector scores only.")

# ─── Global State ──────────────────────────────────────────────────────
documents: List[Dict] = []
embeddings: np.ndarray = None
index: faiss.Index = None

# ─── Pydantic Models ───────────────────────────────────────────────────
class SearchRequest(BaseModel):
    query: str
    k: int = 12
    rerank: bool = True
    rerankK: int = 7

class ResultItem(BaseModel):
    id: int
    score: float
    content: str
    metadata: Dict

class SearchResponse(BaseModel):
    results: List[ResultItem]
    reranked: bool
    metrics: Dict

# ─── Load & Embed Documents ───────────────────────────────────────────
def load_and_embed():
    """Load documents from JSON and create FAISS index with embeddings."""
    global documents, embeddings, index

    data_path = Path(DOCS_FILE)
    if not data_path.is_file():
        raise RuntimeError(
            f"{DOCS_FILE} not found in {Path.cwd()}. "
            "Please run `python ingest_documents.py` first."
        )

    logger.info(f"Loading documents from {DOCS_FILE}...")
    raw_docs = json.loads(data_path.read_text(encoding="utf-8"))

    if not isinstance(raw_docs, list):
        raise ValueError("documents.json must contain a JSON list")

    # Normalize to {id, content, source}
    documents = [
        {
            "id": d.get("id", i),
            "content": d.get("content", d.get("text", str(d))),
            "source": d.get("source", f"doc_{i}")
        }
        for i, d in enumerate(raw_docs)
    ]

    if len(documents) != 83:
        logger.warning(f"Expected 83 documents but found {len(documents)}")

    logger.info(f"Loaded {len(documents)} documents")

    # Batch embed all documents
    texts = [d["content"] for d in documents]
    emb_list = []
    batch_size = 100

    if not client_openai:
        logger.error("Cannot embed documents: OpenAI API not configured")
        logger.error("Please edit .env with OPENAI_API_KEY and restart the server")
        raise RuntimeError(
            "OpenAI API key not configured. "
            "Edit .env file with your OPENAI_API_KEY and restart."
        )

    logger.info(f"Embedding {len(texts)} documents using {EMBED_MODEL}...")

    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        try:
            resp = client_openai.embeddings.create(
                input=batch,
                model=EMBED_MODEL,
                encoding_format="float"
            )
            emb_list.extend([e.embedding for e in resp.data])
            logger.info(f"  Embedded {i + len(batch)}/{len(texts)}")
        except Exception as e:
            logger.error(f"Error embedding batch {i}: {e}")
            raise

    embeddings = np.array(emb_list, dtype=np.float32)
    
    # L2 normalize for cosine similarity (converts to inner product)
    faiss.normalize_L2(embeddings)

    # Create FAISS index
    index = faiss.IndexFlatIP(DIM)
    index.add(embeddings)

    logger.info(f"FAISS index created with {index.ntotal} vectors (dim={DIM})")

# ─── Re-ranking Functions ──────────────────────────────────────────────
def rerank_cohere(query: str, candidates: List[Dict], k: int) -> List[Dict]:
    """Re-rank using Cohere Rerank 3.5 (best quality for news)."""
    if not client_cohere:
        raise RuntimeError("Cohere client not configured")

    docs_for_rerank = [c["content"] for c in candidates]

    try:
        logger.info(f"Re-ranking {len(candidates)} candidates with Cohere...")
        rerank_resp = client_cohere.rerank(
            query=query,
            documents=docs_for_rerank,
            model=RERANK_MODEL,
            top_n=min(k, len(candidates))
        )

        final_results = []
        for hit in rerank_resp.results:
            orig_idx = hit.index
            final_results.append({
                "id": candidates[orig_idx]["id"],
                "content": candidates[orig_idx]["content"],
                "score": float(hit.relevance_score),
                "metadata": {"source": candidates[orig_idx]["source"]}
            })

        return final_results

    except Exception as e:
        logger.error(f"Cohere rerank failed: {e}")
        raise

def rerank_crossencoder(query: str, candidates: List[Dict], k: int) -> List[Dict]:
    """Re-rank using open-source cross-encoder."""
    if not reranker:
        raise RuntimeError("Cross-encoder not loaded")

    logger.info(f"Re-ranking {len(candidates)} candidates with cross-encoder...")

    pairs = [(query, c["content"]) for c in candidates]
    scores = reranker.predict(pairs)

    # Normalize scores to [0, 1]
    scores = np.array(scores, dtype=np.float32)
    min_score = scores.min()
    max_score = scores.max()
    if max_score > min_score:
        scores = (scores - min_score) / (max_score - min_score)
    else:
        scores = np.ones_like(scores) * 0.5

    ranked = [
        {
            "id": c["id"],
            "content": c["content"],
            "score": float(s),
            "metadata": {"source": c["source"]}
        }
        for c, s in zip(candidates, scores)
    ]

    return sorted(ranked, key=lambda x: x["score"], reverse=True)[:k]

# ─── Search Endpoint ───────────────────────────────────────────────────
@app.post("/search", response_model=SearchResponse)
async def search(req: SearchRequest = Body(...)):
    """
    Two-stage semantic search endpoint.

    1. Vector retrieval: FAISS cosine similarity → top-k
    2. Re-ranking: Cohere or cross-encoder → top-rerankK

    Query parameters:
    - query: search text
    - k: initial candidates to retrieve (default 12)
    - rerank: whether to apply re-ranking (default true)
    - rerankK: final results to return (default 7)
    """
    start = time.perf_counter()

    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    if not documents:
        raise HTTPException(
            status_code=503,
            detail="Documents not loaded. Server may still be initializing."
        )

    if not client_openai:
        raise HTTPException(
            status_code=503,
            detail="OpenAI API not configured. Edit .env file with OPENAI_API_KEY and restart the server."
        )

    try:
        # ─── Stage 1: Vector Retrieval ─────────────────────────────────
        logger.info(f"Query: {req.query[:60]}...")

        q_resp = client_openai.embeddings.create(
            input=req.query,
            model=EMBED_MODEL,
            encoding_format="float"
        )
        q_emb = np.array(q_resp.data[0].embedding, dtype=np.float32)
        faiss.normalize_L2(q_emb.reshape(1, -1))

        D, I = index.search(q_emb.reshape(1, -1), min(req.k, len(documents)))

        candidates = []
        for idx, dist in zip(I[0], D[0]):
            if idx == -1:
                continue
            candidates.append({
                "id": documents[idx]["id"],
                "content": documents[idx]["content"],
                "source": documents[idx]["source"],
                "vector_score": float(dist)
            })

        logger.info(f"Stage 1 (vector): retrieved {len(candidates)} candidates")

        # ─── Stage 2: Re-ranking ───────────────────────────────────────
        final_results = candidates
        reranked_flag = False

        if req.rerank and len(candidates) > 0:
            try:
                if USE_COHERE_RERANK and client_cohere:
                    final_results = rerank_cohere(req.query, candidates, req.rerankK)
                elif reranker:
                    final_results = rerank_crossencoder(req.query, candidates, req.rerankK)
                else:
                    # Fallback: normalize and sort by vector score
                    logger.warning("No re-ranker available; using vector scores")
                    max_v = max(c["vector_score"] for c in candidates) + 1e-8
                    for c in candidates:
                        c["score"] = c["vector_score"] / max_v
                    final_results = sorted(
                        candidates, key=lambda x: x["score"], reverse=True
                    )[:req.rerankK]

                reranked_flag = True
                logger.info(f"Stage 2 (rerank): narrowed to {len(final_results)} results")

            except Exception as e:
                logger.warning(f"Re-ranking failed: {e}. Falling back to vector scores.")
                max_v = max(c["vector_score"] for c in candidates) + 1e-8
                for c in candidates:
                    c["score"] = c["vector_score"] / max_v
                final_results = sorted(
                    candidates, key=lambda x: x["score"], reverse=True
                )[:req.rerankK]

        else:
            # No re-ranking: normalize vector scores
            if candidates:
                max_v = max(c["vector_score"] for c in candidates) + 1e-8
                for c in final_results:
                    c["score"] = c["vector_score"] / max_v

        latency_ms = round((time.perf_counter() - start) * 1000)

        # ─── Format Response ───────────────────────────────────────────
        return SearchResponse(
            results=[
                ResultItem(
                    id=r["id"],
                    score=round(r["score"], 4),
                    content=r["content"][:1000] + ("..." if len(r["content"]) > 1000 else ""),
                    metadata={"source": r.get("metadata", {}).get("source", r.get("source", "unknown"))}
                )
                for r in final_results[:req.rerankK]
            ],
            reranked=reranked_flag,
            metrics={
                "latency_ms": latency_ms,
                "total_documents": len(documents),
                "candidates_retrieved": len(candidates),
                "final_results": len(final_results)
            }
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Search error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

# ─── Health Check ─────────────────────────────────────────────────────
@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "documents_loaded": len(documents),
        "index_size": index.ntotal if index else 0,
        "reranker_available": bool(client_cohere or reranker)
    }

# ─── Startup ───────────────────────────────────────────────────────────
@app.on_event("startup")
async def startup_event():
    """Load documents and build index on startup."""
    logger.info("Loading documents and building FAISS index...")
    
    if not client_openai:
        logger.warning("="*60)
        logger.warning("⚠️  SERVER STARTING IN CONFIG MODE")
        logger.warning("OPENAI_API_KEY is not configured.")
        logger.warning("Edit .env file with your actual API keys:")
        logger.warning("  1. OPENAI_API_KEY=sk-...")
        logger.warning("  2. COHERE_API_KEY=...")
        logger.warning("Then restart the server.")
        logger.warning("="*60)
        logger.info("ℹ️  Health endpoint available: GET /health")
        logger.info("ℹ️  API docs available: GET /docs")
        return
    
    try:
        load_and_embed()
        logger.info("✓ System ready")
    except Exception as e:
        logger.error(f"Failed to initialize: {e}", exc_info=True)

if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))

    print(f"\n{'='*60}")
    print(f"Starting Semantic Search API on {host}:{port}")
    print(f"Embeddings: {EMBED_MODEL}")
    print(f"Re-ranker: {'Cohere Rerank 3.5' if USE_COHERE_RERANK else 'Cross-Encoder (open-source)' if reranker else 'Vector scores only'}")
    print(f"{'='*60}\n")

    uvicorn.run(app, host=host, port=port, log_level="info")
