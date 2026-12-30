#!/usr/bin/env python3
"""
Script to download and setup FFmpeg for the music bot
"""

import os
import subprocess
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

def download_ffmpeg_windows():
    """Download FFmpeg from GitHub for Windows"""
    try:
        print("📥 Downloading FFmpeg for Windows...")
        
        ffmpeg_dir = Path("C:\\ffmpeg")
        bin_dir = ffmpeg_dir / "bin"
        
        # Check if already exists
        if bin_dir.exists() and (bin_dir / "ffmpeg.exe").exists():
            print("✅ FFmpeg already installed at:", ffmpeg_dir)
            add_to_path(str(bin_dir))
            return True
        
        # Create directory
        ffmpeg_dir.mkdir(parents=True, exist_ok=True)
        
        # Download FFmpeg (full build)
        url = "https://github.com/GyanD/codexffmpeg/releases/download/8.1/ffmpeg-8.1-full_build.zip"
        zip_path = ffmpeg_dir / "ffmpeg.zip"
        
        print(f"   Downloading from: {url}")
        urllib.request.urlretrieve(url, zip_path)
        print(f"✅ Downloaded ({zip_path.stat().st_size / 1024 / 1024:.1f} MB)")
        
        # Extract
        print("   Extracting...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(ffmpeg_dir)
        print("✅ Extraction complete")
        
        # Find and move bin contents
        extracted = ffmpeg_dir / "ffmpeg-8.1-full_build"
        if extracted.exists():
            bin_src = extracted / "bin"
            bin_dst = ffmpeg_dir / "bin"
            if not bin_dst.exists() and bin_src.exists():
                shutil.move(str(bin_src), str(bin_dst))
                print("✅ FFmpeg bin folder ready")
        
        # Cleanup
        zip_path.unlink()
        if extracted.exists():
            shutil.rmtree(extracted)
        
        # Add to PATH
        add_to_path(str(bin_dir))
        
        print(f"\n✅ FFmpeg installed at: {ffmpeg_dir}")
        print(f"✅ Binary location: {bin_dir / 'ffmpeg.exe'}")
        return True
        
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return False

def add_to_path(ffmpeg_bin_path):
    """Add FFmpeg to user PATH"""
    try:
        import winreg
        
        # Add to user PATH
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Environment')
        current_path = winreg.QueryValueEx(key, 'PATH')[0]
        
        if ffmpeg_bin_path not in current_path:
            new_path = f"{current_path};{ffmpeg_bin_path}"
            winreg.SetValueEx(key, 'PATH', 0, winreg.REG_EXPAND_SZ, new_path)
            winreg.CloseKey(key)
            print(f"✅ Added to PATH: {ffmpeg_bin_path}")
        
        # Notify system of PATH change
        subprocess.run([
            'powershell', '-Command',
            'if ([Environment]::GetEnvironmentVariable("UPDATEVARS", "User")) { exit 1 }'
        ], capture_output=True)
        
    except Exception as e:
        print(f"⚠️  Could not add to PATH: {e}")
        print(f"   Manual PATH add: {ffmpeg_bin_path}")

if __name__ == "__main__":
    success = download_ffmpeg_windows()
    sys.exit(0 if success else 1)
