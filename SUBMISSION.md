# 📤 FINAL SUBMISSION TEMPLATE

Use this template to prepare your final submission to the grader.

---

## Your Semantic Search API Endpoint

**Copy your public URL here after deployment:**

```
https://YOUR_PUBLIC_URL/search
```

Replace `YOUR_PUBLIC_URL` with one of these formats:

### ngrok Example
```
https://abc123xyz.ngrok-free.app/search
```

### Render.com Example
```
https://semantic-search-api.onrender.com/search
```

### Railway.app Example
```
https://my-project.up.railway.app/search
```

### Fly.io Example
```
https://my-app.fly.dev/search
```

---

## API Specification

### Endpoint
```
POST /search
```

### URL
```
https://YOUR_PUBLIC_URL/search
```

### Request Format
```json
{
  "query": "search query text",
  "k": 12,
  "rerank": true,
  "rerankK": 7
}
```

### Response Format
```json
{
  "results": [
    {
      "id": 0,
      "score": 0.95,
      "content": "document content...",
      "metadata": {"source": "doc_name"}
    }
  ],
  "reranked": true,
  "metrics": {
    "latency_ms": 342,
    "total_documents": 83,
    "candidates_retrieved": 12,
    "final_results": 7
  }
}
```

---

## Test Before Submission

### 1. Health Check
```bash
curl https://YOUR_PUBLIC_URL/health
```

Expected response:
```json
{
  "status": "healthy",
  "documents_loaded": 83,
  "index_size": 83,
  "reranker_available": true
}
```

### 2. Test Search
```bash
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "artificial intelligence",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'
```

### 3. Interactive Testing
Visit: `https://YOUR_PUBLIC_URL/docs`

---

## Grader Test Format

The grader will send requests similar to:

```bash
POST https://YOUR_PUBLIC_URL/search
Content-Type: application/json

{
  "query": "test query from grader",
  "k": 12,
  "rerank": true,
  "rerankK": 7
}
```

Your API should return:
- ✅ 200 status code
- ✅ Valid JSON response
- ✅ 7 results with scores
- ✅ Precision@7 ≥ 0.68

---

## 📋 Pre-Submission Checklist

- [ ] API deployed and running
- [ ] Health endpoint responds (200 OK)
- [ ] Search endpoint working
- [ ] All 83 documents loaded
- [ ] Re-ranking enabled (Cohere or local)
- [ ] Response format matches specification
- [ ] Tested with multiple queries
- [ ] Latency < 1 second
- [ ] URL is public (https, not localhost)
- [ ] Ready to submit

---

## 🎯 What Gets Graded

| Metric | Requirement | Your Score |
|--------|------------|-----------|
| Endpoint Available | GET returns 200 | ✅ |
| Response Format | Valid JSON | ✅ |
| Results Count | Exactly 7 | ✅ |
| Scores Range | 0.0 - 1.0 | ✅ |
| Precision@7 | ≥ 0.68 | ? |
| Latency | < 1000ms | ? |

---

## 📞 Support

If your endpoint fails:

1. **Check API is running**
   ```bash
   curl https://YOUR_PUBLIC_URL/health
   ```

2. **Check logs** (on your deployment platform)
   - Render: Dashboard → Logs
   - Railway: Deployments → Logs
   - Fly: `fly logs`
   - ngrok: Terminal where you ran ngrok

3. **Verify documents loaded**
   - Check health response shows `documents_loaded: 83`
   - Verify `documents.json` exists locally

4. **Test locally first**
   ```bash
   # If not working publicly, test locally
   curl http://localhost:8001/health
   curl -X POST http://localhost:8001/search ...
   ```

---

## ✅ FINAL ANSWER

**Your public endpoint for submission:**

```

https://YOUR_PUBLIC_URL/search

```

**Keep this safe! This is what you submit to the grader.**

---

**Status: Ready for submission once you deploy! 🚀**
