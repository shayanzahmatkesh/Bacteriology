<#
.SYNOPSIS
    Validates the Medical Bacteriology Portal and (optionally) serves it.
    The old python/build_bacteriology_modules.py, python/generate_mindmaps.py
    and python/server.py no longer exist in this tree (audit §9.5/§10).
    Real pipeline: make validate / make pdf-fa / make export-assets
    (see Makefile; PDF generator is ../pdf-engine/engine.py, FA-only).
#>
param(
    [switch]$Serve,
    [int]$Port = 8000
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    Write-Host "[1/2] Validating JS syntax, JSON and export-assets freshness..." -ForegroundColor Green
    python scripts/build_export_assets.py --check
    if ($Serve) {
        Write-Host "[2/2] Serving on http://127.0.0.1:$Port ..." -ForegroundColor Cyan
        python -m http.server $Port
    } else {
        Write-Host "[2/2] Done. For FA PDFs run: make pdf-fa" -ForegroundColor Cyan
    }
} finally {
    Pop-Location
}
