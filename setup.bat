@echo off
REM Quick setup script for Windows

echo ==================================
echo Semantic Search API - Quick Setup
echo ==================================

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ Python not found. Install Python 3.9+ from python.org
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ %PYTHON_VERSION%

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Create .env
if not exist .env (
    echo.
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo ⚠️  Edit .env with your API keys:
    echo    - OPENAI_API_KEY
    echo    - COHERE_API_KEY
)

REM Check for documents
if not exist documents.json (
    echo.
    echo ⚠️  documents.json not found
    echo Please run: python ingest_documents.py --source documents_raw
)

echo.
echo ==================================
echo ✓ Setup complete!
echo.
echo Next steps:
echo 1. Edit .env with your API keys
echo 2. Run: python ingest_documents.py --source documents_raw
echo 3. Run: python app.py
echo 4. Test: python test_api.py
echo ==================================
pause
