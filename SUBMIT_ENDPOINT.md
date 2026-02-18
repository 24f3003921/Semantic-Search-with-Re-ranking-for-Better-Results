# 📤 ENDPOINT SUBMISSION TEMPLATE

## What You're Submitting

Your **semantic search API** with a POST endpoint that:
- Takes a search query + parameters
- Returns 7 ranked results  
- Scores for Precision@7 ≥ 0.68

---

## 📍 Your Endpoint Format

**You need to provide this to the grader:**

```
POST https://YOUR_PUBLIC_URL/search
```

Replace `YOUR_PUBLIC_URL` with your actual deployed service.

---

## 🌐 How to Get YOUR_PUBLIC_URL

### Option A: Render.com (RECOMMENDED - Takes 5 min)
```
1. Push code to GitHub: https://github.com/new
2. Go to: https://render.com
3. New Web Service → Connect GitHub
4. Build: pip install -r requirements.txt
5. Start: python app.py
6. Add env: OPENAI_API_KEY, COHERE_API_KEY
7. Deploy (wait 2-3 min)
8. Your URL appears in dashboard

Result: https://your-service-name.onrender.com/search
```

### Option B: Railway.app
```
1. Push to GitHub
2. Go to: https://railway.app
3. New Project → Deploy from GitHub
4. Add env vars
5. Deploy

Result: https://your-project.up.railway.app/search
```

### Option C: Fly.io
```
1. Push to GitHub
2. Install fly CLI
3. Run: fly launch
4. fly secrets set OPENAI_API_KEY=...
5. fly deploy

Result: https://your-app.fly.dev/search
```

---

## ✅ Final Submission Examples

### Render Example
```
POST https://semantic-news-search.onrender.com/search
```

### Railway Example
```
POST https://semantic-api.up.railway.app/search
```

### Fly Example
```
POST https://semantic-api.fly.dev/search
```

---

## 📋 What Grader Will Test

The grader will send POST requests like:

```bash
curl -X POST "https://YOUR_URL/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "test search query",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'
```

Your API should respond with:
```json
{
  "results": [
    {"id": 0, "score": 0.95, "content": "...", "metadata": {...}},
    {"id": 1, "score": 0.92, "content": "...", "metadata": {...}},
    ...
    {"id": 6, "score": 0.70, "content": "...", "metadata": {...}}
  ],
  "reranked": true,
  "metrics": {...}
}
```

**Grader checks:**
- ✅ 200 status code (not 500, 503, etc)
- ✅ Valid JSON response
- ✅ Exactly 7 results
- ✅ Scores between 0.0 - 1.0
- ✅ Precision@7 ≥ 0.68

---

## 🚀 IMMEDIATE NEXT STEPS

### **To Submit You Need:**

1. ✅ Code pushed to GitHub (automatic if you use Render/Railway)
2. ⏳ Deployed service running (Render/Railway/Fly)
3. 📍 Public URL from deployment
4. ✅ API working + returns results
5. 📤 Submit URL to grader

---

## 🎯 QUICKEST PATH RIGHT NOW

**Choose ONE:**

### Path A: Render (Easiest)
```
1. GitHub account: https://github.com
2. Push your code
3. Render account: https://render.com
4. Create service
5. Deploy
6. Get URL
7. Submit
```

### Path B: Railway (Simpler UI)
```
1. GitHub account
2. Push your code
3. Railway account: https://railway.app
4. Create project
5. Deploy
6. Get URL
7. Submit
```

---

## 🤔 Do You Already Have a Deployed URL?

If YES:
```
What is your deployed URL?
(e.g., https://my-service.onrender.com)

I'll give you the exact endpoint to submit.
```

If NO:
```
Choose Render or Railway above
Follow the 5-minute setup
Come back with your URL
I'll help you submit
```

---

## 📝 Your Checklist

- [ ] Code pushed to GitHub
- [ ] Service deployed (Render/Railway/Fly)
- [ ] Got public URL from dashboard
- [ ] Tested local API works
- [ ] Your deployed URL is: ___________________
- [ ] Ready to submit: https://YOUR_URL/search

---

**Tell me: Do you already have a deployed URL, or do you need help deploying?**
