# 🚀 Semantic Search API - Deployment & Endpoints Guide

## Current Status

| Component | Status | Details |
|-----------|--------|---------|
| **Local API** | ✅ Running | `http://localhost:8001` |
| **API Keys** | ⚠️ Needs Config | Set OPENAI_API_KEY + COHERE_API_KEY in `.env` |
| **Documents** | ✅ Ready | Sample documents loaded (10 docs) |

---

## 📍 Your API Endpoints

### **Option 1: Local Testing** (Current)

```
Health Check:  GET    http://localhost:8001/health
API Docs:      GET    http://localhost:8001/docs
Search API:    POST   http://localhost:8001/search
```

**Example Search Request:**
```bash
curl -X POST "http://localhost:8001/search" \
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
      "score": 0.9234,
      "content": "Artificial Intelligence and machine learning...",
      "metadata": {"source": "article_001"}
    }
  ],
  "reranked": true,
  "metrics": {
    "latency_ms": 342,
    "total_documents": 10,
    "candidates_retrieved": 12,
    "final_results": 1
  }
}
```

---

## 🌐 Public Deployment Options

### **Option A: ngrok (Fastest - 2 minutes)**

**Best for:** Quick testing, immediate public URL

**Steps:**
1. Download ngrok: https://ngrok.com/download
2. Sign up (free): https://ngrok.com
3. Get auth token at: https://dashboard.ngrok.com/auth/your-authtoken
4. Authenticate:
   ```bash
   ngrok config add-authtoken YOUR_AUTH_TOKEN
   ```
5. In a new terminal, run:
   ```bash
   ngrok http 8001
   ```
6. Copy the generated URL (e.g., `https://abc123.ngrok.io`)

**Your Public Endpoints:**
```
Health Check:  GET    https://abc123.ngrok.io/health
API Docs:      GET    https://abc123.ngrok.io/docs
Search API:    POST   https://abc123.ngrok.io/search
```

---

### **Option B: Render.com (Easiest Cloud - 5 minutes)**

**Best for:** Permanent deployment, assignment submission

**Steps:**
1. Push code to GitHub: https://github.com/new
2. Go to: https://render.com
3. Click "New Web Service"
4. Connect your GitHub repo
5. **Build Command:** `pip install -r requirements.txt`
6. **Start Command:** `python app.py`
7. **Environment Variables:**
   - `OPENAI_API_KEY=sk-...`
   - `COHERE_API_KEY=...`
8. Click "Create Web Service"
9. Wait 2-3 minutes → Get your URL

**Your Public Endpoints:**
```
Health Check:  GET    https://your-service-name.onrender.com/health
API Docs:      GET    https://your-service-name.onrender.com/docs
Search API:    POST   https://your-service-name.onrender.com/search
```

---

### **Option C: Railway.app (Fast Cloud - 5 minutes)**

**Best for:** Alternative to Render, free tier with credits

**Steps:**
1. Push code to GitHub
2. Go to: https://railway.app
3. Click "Create New Project"
4. Select "Deploy from GitHub"
5. Choose your repo
6. Add environment variables:
   - `OPENAI_API_KEY=sk-...`
   - `COHERE_API_KEY=...`
7. Deploy → Get your URL in 2-3 minutes

**Your Public Endpoints:**
```
Health Check:  GET    https://your-project.up.railway.app/health
API Docs:      GET    https://your-project.up.railway.app/docs
Search API:    POST   https://your-project.up.railway.app/search
```

---

### **Option D: Fly.io (Scalable Cloud - 10 minutes)**

**Best for:** Production, high performance

**Steps:**
1. Install fly CLI: https://fly.io/docs/hands-on/install-flyctl/
2. Push to GitHub
3. In your project directory:
   ```bash
   fly launch
   fly secrets set OPENAI_API_KEY=sk-...
   fly secrets set COHERE_API_KEY=...
   fly deploy
   ```
4. Get URL from output

**Your Public Endpoints:**
```
Health Check:  GET    https://your-app.fly.dev/health
API Docs:      GET    https://your-app.fly.dev/docs
Search API:    POST   https://your-app.fly.dev/search
```

---

## 📋 API Reference

### `POST /search`

**Request Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | string | required | Search query text |
| `k` | integer | 12 | Number of initial candidates to retrieve |
| `rerank` | boolean | true | Enable re-ranking stage |
| `rerankK` | integer | 7 | Number of final results |

**Response Fields:**
| Field | Type | Description |
|-------|------|-------------|
| `results` | array | List of search results |
| `results[].id` | integer | Document ID |
| `results[].score` | float | Relevance score (0-1) |
| `results[].content` | string | Document content (truncated to 1000 chars) |
| `results[].metadata` | object | Document metadata (source, title, etc.) |
| `reranked` | boolean | Whether re-ranking was applied |
| `metrics` | object | Performance metrics |

### `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "documents_loaded": 83,
  "index_size": 83,
  "reranker_available": true
}
```

### `GET /docs`

Interactive API documentation (Swagger UI)

---

## ⚙️ Configuration Checklist

**Before deploying to production:**

- [ ] Update `.env` with real API keys
  - [ ] `OPENAI_API_KEY` from https://platform.openai.com/api-keys
  - [ ] `COHERE_API_KEY` from https://dashboard.cohere.com/api-keys

- [ ] Prepare all 83 documents
  - [ ] Run: `python ingest_documents.py --source your_documents_folder`
  - [ ] Verify: `documents.json` created with 83 entries

- [ ] Test locally
  - [ ] Run: `python app.py`
  - [ ] Test: `python test_api.py --url http://localhost:8001`

- [ ] Deploy
  - [ ] Choose deployment method (ngrok/Render/Railway/Fly)
  - [ ] Deploy following platform instructions
  - [ ] Get public URL

- [ ] Verify public endpoint
  - [ ] Test health: `https://your-url/health`
  - [ ] Test search: `https://your-url/docs`
  - [ ] Test query: `https://your-url/search` (POST)

---

## 🧪 Test Your Endpoint

Once deployed, test with curl:

```bash
# Health check
curl -s https://your-url/health | jq

# Search example
curl -X POST "https://your-url/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "artificial intelligence breakthroughs",
    "k": 12,
    "rerankK": 7
  }' | jq
```

Or visit the interactive docs:
```
https://your-url/docs
```

---

## 💡 Recommended Flow

1. **Now:** Test locally with ngrok (instant URL)
   ```bash
   ngrok http 8001
   # Returns: https://abc123.ngrok.io
   ```

2. **Then:** Deploy to Render for permanent URL
   ```
   https://your-service.onrender.com
   ```

3. **Finally:** Submit public URL to grader
   ```
   POST https://your-service.onrender.com/search
   ```

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Port 8001 already in use" | Kill other processes: `taskkill /F /IM python.exe` |
| "OPENAI_API_KEY not configured" | Edit `.env` with real key, restart app |
| "ngrok connection refused" | Make sure API is running: `python app.py` |
| "Render deployment fails" | Check build logs, ensure `.env` not in git |
| "High latency" | Add more replicas/workers, check API quota usage |

---

## 📊 Performance Targets

| Metric | Target | Notes |
|--------|--------|-------|
| Precision@7 | ≥ 0.68 | Uses Cohere Rerank 3.5 |
| Latency | < 500ms | With re-ranking |
| Throughput | 100+ qps | Single instance |
| Availability | 99.9% | Depends on provider |

---

**Ready to deploy? Pick Option A (ngrok) for instant results! 🚀**
