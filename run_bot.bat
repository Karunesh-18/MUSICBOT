@echo off
REM Activation script for Music Bot (Windows)
REM This script sets up the environment and starts the bot

echo [Music Bot Setup]
echo.

REM Add FFmpeg to PATH
set "PATH=C:\ffmpeg\bin;%PATH%"
echo [✓] FFmpeg added to PATH

REM Activate virtual environment
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [✗] Failed to activate virtual environment
    exit /b 1
)
echo [✓] Virtual environment activated

echo.
echo [Ready] Starting Discord Music Bot...
echo.

REM Run the bot
python discord_music_bot.py

if errorlevel 1 (
    echo.
    echo [✗] Bot exited with an error
    pause
)
