# QUICK START GUIDE

## 5-Minute Setup

### 1. Install Dependencies
```bash
cd semantic-search-api
pip install -r requirements.txt
```

### 2. Configure API Keys
```bash
cp .env.example .env
# Edit .env and add:
# OPENAI_API_KEY=sk-...
# COHERE_API_KEY=...
```

### 3. Prepare Documents
```bash
# Place your 83 documents in a directory (e.g., documents_raw/)
# Then ingest:
python ingest_documents.py --source documents_raw --output documents.json
```

**Sample for testing:**
```bash
# Use the sample documents to verify setup:
cp documents_sample.json documents.json
python app.py
```

### 4. Run API
```bash
python app.py
```

Visit: http://localhost:8000/docs (interactive API docs)

### 5. Test Search
```bash
python test_api.py --query "artificial intelligence"
```

---

## Deploy to Internet

### Option A: ngrok (Fastest)
```bash
# Terminal 1:
python app.py

# Terminal 2:
ngrok http 8000
```
Copy the HTTPS URL → submit to grader

### Option B: Render.com (Easiest for Beginners)
1. Push repo to GitHub
2. Go to render.com → New Web Service
3. Connect your GitHub repo
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `python app.py`
6. Add env vars: `OPENAI_API_KEY`, `COHERE_API_KEY`
7. Click Deploy → get URL

---

## API Endpoint

**POST** `/search`

```bash
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "artificial intelligence",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'
```

**Response:**
```json
{
  "results": [
    {
      "id": 0,
      "score": 0.95,
      "content": "AI and machine learning...",
      "metadata": {"source": "article_001"}
    }
  ],
  "reranked": true,
  "metrics": {
    "latency_ms": 342,
    "total_documents": 83
  }
}
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `OPENAI_API_KEY not set` | Edit `.env` and restart app |
| `documents.json not found` | Run `python ingest_documents.py --source documents_raw` |
| `ImportError: faiss` | `pip install faiss-cpu` |
| Slow responses | Check internet (API calls) or use local re-ranker |

---

## Performance Tips

✓ **For Precision@7 ≥ 0.68:**
- Use Cohere Rerank 3.5 (best)
- Set k=12, rerankK=7
- Use OpenAI text-embedding-3-small

✓ **For Faster Speed:**
- Use local cross-encoder (no API call latency)
- Deploy on GPU instance
- Cache embeddings

---

## File Structure

```
semantic-search-api/
├── app.py                    ← Main API
├── ingest_documents.py       ← Load your 83 documents
├── test_api.py              ← Quick test script
├── requirements.txt         ← Dependencies
├── .env                     ← Your API keys (edit this!)
├── documents.json           ← Generated: 83 documents
├── README.md                ← Full documentation
└── QUICKSTART.md           ← This file
```

---

## Next Steps

See [README.md](README.md) for:
- Full architecture documentation
- Advanced configuration
- Deployment options
- Performance optimization
