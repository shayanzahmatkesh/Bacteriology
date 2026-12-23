<#
.SYNOPSIS
    Builds and validates the Medical Bacteriology Portal (modules, A4 mindmaps, and integrity checks).
#>
param(
    [switch]$Serve,
    [int]$Port = 8000
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    Write-Host "[1/3] Building portal modules from canonical chapters & quizzes..." -ForegroundColor Green
    python python/build_bacteriology_modules.py
    Write-Host "[2/3] Generating 24 session mindmaps (PNG, PDF A4 Landscape, Word A4 Landscape)..." -ForegroundColor Green
    python python/generate_mindmaps.py
    if ($Serve) {
        Write-Host "[3/3] Starting Python backend on http://127.0.0.1:$Port ..." -ForegroundColor Cyan
        python python/server.py $Port
    } else {
        Write-Host "[3/3] Build complete! Run with -Serve to launch locally." -ForegroundColor Cyan
    }
} finally {
    Pop-Location
}
