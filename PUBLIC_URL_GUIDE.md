# 🌐 Public URL Configuration Guide

## Your Endpoints After Deployment

Replace `localhost:8001` with your public URL in the format shown below for each deployment option.

---

## 📋 Deployment Options & URL Formats

### **Option 1: ngrok**

**Get your URL:**
```bash
ngrok http 8001
```

**Output will show:**
```
Forwarding  https://your-random-id.ngrok-free.app → http://localhost:8001
```

**Replace in your endpoints:**

| Local | Public |
|-------|--------|
| `http://localhost:8001/health` | `https://your-random-id.ngrok-free.app/health` |
| `http://localhost:8001/docs` | `https://your-random-id.ngrok-free.app/docs` |
| `http://localhost:8001/search` | `https://your-random-id.ngrok-free.app/search` |

**Example:**
```bash
# Test health
curl https://abc123xyz.ngrok-free.app/health

# Test search
curl -X POST "https://abc123xyz.ngrok-free.app/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "artificial intelligence",
    "k": 12,
    "rerankK": 7
  }'
```

---

### **Option 2: Render.com**

**Get your URL:**
- After deploying to Render, you'll see: `https://your-service-name.onrender.com`

**Replace in your endpoints:**

| Local | Public |
|-------|--------|
| `http://localhost:8001/health` | `https://your-service-name.onrender.com/health` |
| `http://localhost:8001/docs` | `https://your-service-name.onrender.com/docs` |
| `http://localhost:8001/search` | `https://your-service-name.onrender.com/search` |

**Example:**
```bash
# Test health
curl https://semantic-search-api.onrender.com/health

# Test search
curl -X POST "https://semantic-search-api.onrender.com/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "artificial intelligence",
    "k": 12,
    "rerankK": 7
  }'
```

---

### **Option 3: Railway.app**

**Get your URL:**
- After deploying to Railway, you'll see: `https://your-project.up.railway.app`

**Replace in your endpoints:**

| Local | Public |
|-------|--------|
| `http://localhost:8001/health` | `https://your-project.up.railway.app/health` |
| `http://localhost:8001/docs` | `https://your-project.up.railway.app/docs` |
| `http://localhost:8001/search` | `https://your-project.up.railway.app/search` |

**Example:**
```bash
curl -X POST "https://semantic-search-api.up.railway.app/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "breaking news",
    "k": 12,
    "rerankK": 7
  }'
```

---

### **Option 4: Fly.io**

**Get your URL:**
- After deploying to Fly.io, you'll see: `https://your-app.fly.dev`

**Replace in your endpoints:**

| Local | Public |
|-------|--------|
| `http://localhost:8001/health` | `https://your-app.fly.dev/health` |
| `http://localhost:8001/docs` | `https://your-app.fly.dev/docs` |
| `http://localhost:8001/search` | `https://your-app.fly.dev/search` |

**Example:**
```bash
curl -X POST "https://my-semantic-search.fly.dev/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "climate change",
    "k": 12,
    "rerankK": 7
  }'
```

---

## 🧪 Testing Your Public Endpoint

### **1. Health Check (Quick Verification)**
```bash
# Replace YOUR_PUBLIC_URL with your actual URL
curl https://YOUR_PUBLIC_URL/health

# Expected response:
# {"status":"healthy","documents_loaded":83,"index_size":83,"reranker_available":true}
```

### **2. Interactive Documentation**
Visit in your browser:
```
https://YOUR_PUBLIC_URL/docs
```
This opens the Swagger UI where you can test the API directly.

### **3. Test Search Query**
```bash
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "your search query here",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'
```

### **4. Test with Different Queries**
```bash
# Example 1: Technology news
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"artificial intelligence advances"}'

# Example 2: Climate news
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"climate change policy"}'

# Example 3: Finance news
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"cryptocurrency market"}'
```

---

## 📝 Complete URL Template

Use this template to document your working endpoint:

```
Service Provider: [ngrok / Render / Railway / Fly.io]
Base URL: https://YOUR_PUBLIC_URL

Health Check:  https://YOUR_PUBLIC_URL/health
Documentation: https://YOUR_PUBLIC_URL/docs
Search API:    https://YOUR_PUBLIC_URL/search (POST)
```

---

## 📤 Submitting to Grader

**Final endpoint to submit:**
```
https://YOUR_PUBLIC_URL/search
```

**What the grader will do:**
1. Send POST request to your `/search` endpoint
2. Include JSON with `query`, `k`, `rerank`, `rerankK` parameters
3. Check the response structure and relevance scores
4. Measure Precision@7 (target ≥ 0.68)

**Example grader query:**
```bash
curl -X POST "https://YOUR_PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "test query from grader",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'
```

---

## ✅ Verification Checklist

- [ ] Deployed to your chosen platform (ngrok/Render/Railway/Fly)
- [ ] Got your public URL
- [ ] Verified health endpoint: `GET https://YOUR_URL/health`
- [ ] Tested search: `POST https://YOUR_URL/search`
- [ ] Checked API docs: `https://YOUR_URL/docs`
- [ ] Documented final endpoint
- [ ] Ready to submit: `https://YOUR_URL/search`

---

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| URL not working | Check if service is running, verify platform dashboard |
| 503 Service Unavailable | API not initialized, wait 30-60 seconds for coldstart |
| 500 Internal Server Error | Check API logs, verify OPENAI_API_KEY is set |
| Timeout errors | Check network, verify documents.json is present |
| CORS errors | Add your grader domain to CORS if needed |

---

## 💡 Quick Start Examples

### ngrok (Copy-paste ready)
```bash
# Terminal 1: Start API
cd c:\Users\itsni\ai\semantic-search-api
python app.py

# Terminal 2: Create tunnel
ngrok http 8001

# Get URL from output, e.g.: https://abc123.ngrok-free.app
# Your search endpoint: https://abc123.ngrok-free.app/search
```

### Render (5 minute setup)
```
1. Push code to GitHub
2. Go to render.com
3. New Web Service → Connect GitHub
4. Build: pip install -r requirements.txt
5. Start: python app.py
6. Add env vars: OPENAI_API_KEY, COHERE_API_KEY
7. Deploy
8. Get URL from service page
9. Your search endpoint: https://your-service.onrender.com/search
```

---

**You're ready! Choose your platform and get that public URL! 🚀**
