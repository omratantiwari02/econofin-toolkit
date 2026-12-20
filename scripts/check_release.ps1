$ErrorActionPreference = "Stop"

Write-Host "Installing project and release tools..." -ForegroundColor Cyan
py -m pip install --upgrade pip
py -m pip install -e ".[dev]"

Write-Host "Running tests..." -ForegroundColor Cyan
py -m pytest

Write-Host "Building distributions..." -ForegroundColor Cyan
if (Test-Path dist) { Remove-Item dist -Recurse -Force }
py -m build

Write-Host "Checking distribution metadata..." -ForegroundColor Cyan
py -m twine check dist/*

Write-Host "Release checks passed. Files are in the dist folder." -ForegroundColor Green
