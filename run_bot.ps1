#!/usr/bin/env pwsh
# Activation script for Music Bot (PowerShell)
# This script sets up the environment and starts the bot

Write-Host "[Music Bot Setup]" -ForegroundColor Cyan
Write-Host ""

# Add FFmpeg to PATH
$env:PATH = "C:\ffmpeg\bin;" + $env:PATH
Write-Host "[✓] FFmpeg added to PATH" -ForegroundColor Green

# Activate virtual environment
& ".\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[✗] Failed to activate virtual environment" -ForegroundColor Red
    exit 1
}
Write-Host "[✓] Virtual environment activated" -ForegroundColor Green

Write-Host ""
Write-Host "[Ready] Starting Discord Music Bot..." -ForegroundColor Cyan
Write-Host ""

# Run the bot
python discord_music_bot.py

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[✗] Bot exited with an error" -ForegroundColor Red
    Read-Host "Press Enter to exit"
}
