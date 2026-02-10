# Setup Script for Premium AI Assistant
# Run this in PowerShell

Write-Host "====================================" -ForegroundColor Cyan
Write-Host "Premium AI Assistant - Setup Script" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Please install Python 3.8 or higher" -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists" -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"

# Upgrade pip
Write-Host "`nUpgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# Install dependencies
Write-Host "`nInstalling Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# Check Ollama installation
Write-Host "`nChecking Ollama installation..." -ForegroundColor Yellow
try {
    $ollamaVersion = ollama --version 2>&1
    Write-Host "✓ Ollama is installed" -ForegroundColor Green
} catch {
    Write-Host "⚠ Ollama not found!" -ForegroundColor Red
    Write-Host "Please install Ollama from: https://ollama.ai" -ForegroundColor Yellow
    Write-Host "After installing, run: ollama pull llama3.2:1b" -ForegroundColor Yellow
}

# Pull Ollama model
Write-Host "`nPulling Llama 3.2 1B model (this may take a few minutes)..." -ForegroundColor Yellow
try {
    ollama pull llama3.2:1b
    Write-Host "✓ Model downloaded successfully" -ForegroundColor Green
} catch {
    Write-Host "⚠ Could not download model. Make sure Ollama is running." -ForegroundColor Yellow
}

# Download Whisper model (happens automatically on first use, but we can pre-download)
Write-Host "`nWhisper models will download automatically on first use" -ForegroundColor Yellow

# Download Kokoro voices (happens automatically on first use)
Write-Host "`nKokoro TTS voices will download automatically on first use" -ForegroundColor Yellow

Write-Host "`n====================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the assistant, run:" -ForegroundColor Yellow
Write-Host "  python assistant.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "Available voices:" -ForegroundColor Yellow
Write-Host "  American: af, af_bella, af_sarah, am_adam, am_michael" -ForegroundColor White
Write-Host "  British: bf_emma, bf_isabella, bm_george, bm_lewis" -ForegroundColor White
Write-Host ""
