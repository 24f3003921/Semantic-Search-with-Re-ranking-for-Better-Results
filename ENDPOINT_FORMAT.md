# 📤 FINAL ENDPOINT SUBMISSION

## What You Submit

Based on your deployed service, here's what to give the grader:

---

## If deployed on Render.com:

**Your endpoint:**
```
https://your-service-name.onrender.com/search
```

**Example:**
```
https://semantic-search-api.onrender.com/search
```

---

## If deployed on Railway.app:

**Your endpoint:**
```
https://your-project.up.railway.app/search
```

**Example:**
```
https://semantic-search.up.railway.app/search
```

---

## If deployed on Fly.io:

**Your endpoint:**
```
https://your-app.fly.dev/search
```

**Example:**
```
https://semantic-search-api.fly.dev/search
```

---

## How Grader Will Test It

The grader sends POST requests like:

```bash
POST https://YOUR_URL/search
Content-Type: application/json

{
  "query": "artificial intelligence",
  "k": 12,
  "rerank": true,
  "rerankK": 7
}
```

Your API responds with 7 results.

---

## Your Submission Checklist

- [ ] Deployed service is running
- [ ] Got URL from dashboard
- [ ] Format: `https://YOUR_URL/search`
- [ ] Tested with health check: `https://YOUR_URL/health`
- [ ] Ready to submit

---

## Current Status

**Local API:** ✅ Running at http://localhost:8001
**Deployed:** ⏳ Needs deployment

---

**What's your deployed URL? (or do you need deployment help?)**
