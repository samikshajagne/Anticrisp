$ErrorActionPreference = "Stop"
cd $PSScriptRoot

# 1. Identify valid venv
if (Test-Path "venv\Scripts\python.exe") {
    $VenvPython = "$PSScriptRoot\venv\Scripts\python.exe"
} elseif (Test-Path "anticrisp\.venv\Scripts\python.exe") {
    $VenvPython = "$PSScriptRoot\anticrisp\.venv\Scripts\python.exe"
} else {
    Write-Host "Creating virtual environment..."
    python -m venv venv
    $VenvPython = "$PSScriptRoot\venv\Scripts\python.exe"
}

Write-Host "Using Python: $VenvPython"

Write-Host "Installing/Verifying dependencies..."
& $VenvPython -m pip install -r anticrisp\requirements.txt
& $VenvPython -m pip install thefuzz python-Levenshtein

Write-Host "Starting application on http://localhost:8000 ..."
# Use uvicorn module directly from this python instance to avoid PATH confusion
& $VenvPython -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
