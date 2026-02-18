# 🔄 URL Replacement: localhost:8001 → Your Public URL

## The Pattern

**Local (Development):**
```
http://localhost:8001/search
```

**Public (After Deployment):**
```
https://YOUR_PUBLIC_URL/search
```

---

## Real Examples by Service

### ngrok
```
Local:   http://localhost:8001/search
Public:  https://abc123xyz.ngrok-free.app/search
                    ↑ your random ID from ngrok
```

### Render
```
Local:   http://localhost:8001/search
Public:  https://my-semantic-api.onrender.com/search
                    ↑ your service name
```

### Railway
```
Local:   http://localhost:8001/search
Public:  https://semantic-api.up.railway.app/search
                    ↑ your project name
```

### Fly.io
```
Local:   http://localhost:8001/search
Public:  https://semantic-api-app.fly.dev/search
                    ↑ your app name
```

---

## All Three Endpoints Pattern

### Local (Testing)
```
GET    http://localhost:8001/health
GET    http://localhost:8001/docs
POST   http://localhost:8001/search
```

### Public via ngrok (Example)
```
GET    https://abc123xyz.ngrok-free.app/health
GET    https://abc123xyz.ngrok-free.app/docs
POST   https://abc123xyz.ngrok-free.app/search
```

### Public via Render (Example)
```
GET    https://my-api.onrender.com/health
GET    https://my-api.onrender.com/docs
POST   https://my-api.onrender.com/search
```

---

## Step-by-Step Replacement

**Step 1: Get your public URL**

From ngrok output:
```
Forwarding  https://abc123xyz.ngrok-free.app → http://localhost:8001
                     ↑ Copy this part (without the arrow and http://localhost:8001)
```

**Step 2: Replace in your commands**

Before:
```bash
curl http://localhost:8001/health
```

After:
```bash
curl https://abc123xyz.ngrok-free.app/health
```

**Step 3: For API docs, just add /docs**

Before:
```
http://localhost:8001/docs
```

After:
```
https://abc123xyz.ngrok-free.app/docs
```

**Step 4: For search, use POST**

Before:
```bash
curl -X POST "http://localhost:8001/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"test","k":12,"rerankK":7}'
```

After:
```bash
curl -X POST "https://abc123xyz.ngrok-free.app/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"test","k":12,"rerankK":7}'
```

---

## Quick Copy-Paste Examples

### ngrok Example (Working Right Now)
```
1. Run in new terminal:
   ngrok http 8001

2. You'll see:
   Forwarding  https://xxxxxxxx.ngrok-free.app → http://localhost:8001

3. Copy the URL:
   https://xxxxxxxx.ngrok-free.app

4. Use it for all endpoints:
   https://xxxxxxxx.ngrok-free.app/health
   https://xxxxxxxx.ngrok-free.app/docs
   https://xxxxxxxx.ngrok-free.app/search
```

### Render.com Example
```
1. After deploying to Render, you see:
   https://my-service-name.onrender.com

2. Use it for all endpoints:
   https://my-service-name.onrender.com/health
   https://my-service-name.onrender.com/docs
   https://my-service-name.onrender.com/search
```

---

## What to Submit to Grader

Just the search endpoint:
```
https://YOUR_ACTUAL_URL/search
```

Examples:
- `https://abc123xyz.ngrok-free.app/search`
- `https://my-api.onrender.com/search`
- `https://my-project.up.railway.app/search`
- `https://my-app.fly.dev/search`

The grader will send POST requests to it with JSON payloads.

---

## Important Notes

✅ **Always use HTTPS** (not http)
- ngrok: auto https
- Render: auto https
- Railway: auto https
- Fly: auto https

✅ **The endpoint path is always `/search`**
- Never changes
- POST method required
- JSON content type required

✅ **Keep your URL safe**
- Don't commit to public GitHub
- Don't share publicly
- Only give to grader

---

## Testing Before Submission

```bash
# 1. Health (quick test)
curl https://YOUR_URL/health

# 2. Search (real test)
curl -X POST "https://YOUR_URL/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "test query",
    "k": 12,
    "rerank": true,
    "rerankK": 7
  }'

# 3. Browser (interactive)
https://YOUR_URL/docs
```

---

**Ready? Get your public URL now! 🚀**

Step 1: Choose ngrok, Render, Railway, or Fly
Step 2: Deploy
Step 3: Copy your URL
Step 4: Replace localhost:8001 with your URL
Step 5: Submit https://YOUR_URL/search to grader
