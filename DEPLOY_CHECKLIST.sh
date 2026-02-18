#!/bin/bash
# Semantic Search API - Final Quick Deploy Checklist
# Copy and follow these steps in order

echo "========================================================================"
echo "  SEMANTIC SEARCH API - DEPLOYMENT CHECKLIST"
echo "========================================================================"
echo ""

echo "✅ STEP 1: Verify Local Setup"
echo "   - API running at: http://localhost:8001"
echo "   - Test it: curl http://localhost:8001/health"
echo "   Press Enter to continue..."
read

echo ""
echo "✅ STEP 2: Choose Deployment & Get API Keys"
echo ""
echo "   Option A - ngrok (2 minutes, instant URL)"
echo "   --------"
echo "   1. Download: https://ngrok.com/download"
echo "   2. Sign up: https://ngrok.com"
echo "   3. Get token: https://dashboard.ngrok.com/auth/your-authtoken"
echo "   4. Run: ngrok config add-authtoken YOUR_TOKEN"
echo "   5. In new terminal: ngrok http 8001"
echo "   6. Copy the URL: https://abc123.ngrok-free.app"
echo ""
echo "   Option B - Render.com (5 minutes, permanent)"
echo "   -----------"
echo "   1. Push to GitHub: https://github.com/new"
echo "   2. Go to: https://render.com"
echo "   3. New Web Service → Connect GitHub"
echo "   4. Build: pip install -r requirements.txt"
echo "   5. Start: python app.py"
echo "   6. Env vars: OPENAI_API_KEY, COHERE_API_KEY"
echo "   7. Deploy and get URL"
echo ""
echo "   Which option? (1=ngrok, 2=Render)"
read choice

case $choice in
  1)
    echo ""
    echo "   📍 For ngrok:"
    echo "   1. Open ANOTHER terminal"
    echo "   2. Run: ngrok http 8001"
    echo "   3. You'll see: Forwarding https://abc123.ngrok-free.app → http://localhost:8001"
    echo "   4. Copy that URL (e.g., https://abc123.ngrok-free.app)"
    echo "   5. Come back and paste it below:"
    ;;
  2)
    echo ""
    echo "   📍 For Render:"
    echo "   1. Push this folder to GitHub"
    echo "   2. Go to render.com → New Web Service"
    echo "   3. Fill in the settings (see ENDPOINTS.md)"
    echo "   4. Deploy and wait 2-3 minutes"
    echo "   5. Copy the URL from the dashboard"
    echo "   6. Paste it below:"
    ;;
esac

echo ""
echo "========================================================================"
echo "Enter your PUBLIC URL (e.g., https://abc123.ngrok-free.app):"
read PUBLIC_URL

echo ""
echo "========================================================================"
echo "✅ STEP 3: Test Your Public Endpoint"
echo "========================================================================"
echo ""
echo "   Testing: $PUBLIC_URL"
echo ""

# Test health
curl -s "$PUBLIC_URL/health" > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ Health check: OK"
else
    echo "   ✗ Health check: FAILED"
    echo "   Make sure your service is running and URL is correct"
    exit 1
fi

# Test search
curl -s -X POST "$PUBLIC_URL/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"test","k":12,"rerankK":7}' > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ Search endpoint: OK"
else
    echo "   ✗ Search endpoint: FAILED"
    exit 1
fi

echo ""
echo "========================================================================"
echo "✅ STEP 4: YOUR FINAL ENDPOINT"
echo "========================================================================"
echo ""
echo "   PUBLIC URL: $PUBLIC_URL"
echo ""
echo "   Your endpoints:"
echo "   - Health:  GET  $PUBLIC_URL/health"
echo "   - Docs:    GET  $PUBLIC_URL/docs"
echo "   - Search:  POST $PUBLIC_URL/search"
echo ""

echo "========================================================================"
echo "✅ STEP 5: Submit to Grader"
echo "========================================================================"
echo ""
echo "   POST endpoint to submit:"
echo "   $PUBLIC_URL/search"
echo ""
echo "   Example request:"
echo "   curl -X POST \"$PUBLIC_URL/search\" \\"
echo "     -H \"Content-Type: application/json\" \\"
echo "     -d '{\"query\":\"test\",\"k\":12,\"rerankK\":7}'"
echo ""

echo "========================================================================"
echo "✅ DEPLOYMENT COMPLETE!"
echo "========================================================================"
echo ""
echo "   Save this URL: $PUBLIC_URL/search"
echo ""
echo "   Next steps:"
echo "   1. Test interactively: $PUBLIC_URL/docs"
echo "   2. Run benchmarks: python test_api.py --url $PUBLIC_URL"
echo "   3. Submit to grader: $PUBLIC_URL/search"
echo ""
echo "   ✓ You're ready!"
echo ""
