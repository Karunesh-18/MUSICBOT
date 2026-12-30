#!/usr/bin/env python3
"""
Test script to validate YouTube audio extraction and playback capabilities.
Tests the specific YouTube URL: https://youtu.be/5P7Iax-D4K4?si=f1aVDNwyvpEBvh60
"""

import yt_dlp
import json
import logging
import subprocess
import os

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# yt-dlp configuration (same as in main bot)
ytdl_format_options = {
    'format': 'bestaudio/best',
    'extractaudio': True,
    'audioformat': 'mp3',
    'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
    'restrictfilenames': True,
    'noplaylist': True,
    'nocheckcertificate': True,
    'ignoreerrors': False,
    'logtostderr': False,
    'quiet': False,  # Enable verbose for testing
    'no_warnings': False,
    'default_search': 'auto',
    'source_address': '0.0.0.0',
    'cookiefile': 'cookies.txt',
}

def test_youtube_extraction():
    """Test extracting info from YouTube URL"""
    youtube_url = "https://youtu.be/5P7Iax-D4K4?si=f1aVDNwyvpEBvh60"
    
    logger.info("=" * 60)
    logger.info("YouTube Audio Extraction Test")
    logger.info("=" * 60)
    logger.info(f"Testing URL: {youtube_url}\n")
    
    try:
        ytdl = yt_dlp.YoutubeDL(ytdl_format_options)
        
        logger.info("🔍 Extracting video information...")
        data = ytdl.extract_info(youtube_url, download=False)
        
        # Display extracted information
        logger.info("\n✅ Successfully extracted information!")
        logger.info(f"   Title: {data.get('title', 'N/A')}")
        logger.info(f"   Uploader: {data.get('uploader', 'N/A')}")
        logger.info(f"   Duration: {data.get('duration', 0)} seconds")
        logger.info(f"   Format: {data.get('ext', 'N/A')}")
        logger.info(f"   URL Type: {data.get('_type', 'video')}")
        
        # Check if we have a valid URL for streaming
        if 'url' in data:
            logger.info(f"   ✓ Stream URL available: {data['url'][:80]}...")
            logger.info(f"   ✓ URL length: {len(data['url'])} chars")
        else:
            logger.warning("   ⚠ No direct URL found in data")
        
        # Display available formats
        if 'formats' in data:
            logger.info(f"\n📊 Available formats: {len(data['formats'])}")
            # Show top 5 formats
            for i, fmt in enumerate(data['formats'][:5]):
                fmt_str = f"   - Format {fmt.get('format_id')}: "
                if fmt.get('vcodec') != 'none' and fmt.get('acodec') != 'none':
                    fmt_str += "Video+Audio"
                elif fmt.get('vcodec') != 'none':
                    fmt_str += "Video only"
                elif fmt.get('acodec') != 'none':
                    fmt_str += "Audio only"
                else:
                    fmt_str += "Unknown"
                logger.info(fmt_str)
        
        # Additional metadata
        logger.info(f"\n📝 Additional Info:")
        logger.info(f"   Video ID: {data.get('id', 'N/A')}")
        logger.info(f"   Channel: {data.get('channel', 'N/A')}")
        logger.info(f"   View Count: {data.get('view_count', 'N/A')}")
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ EXTRACTION TEST PASSED")
        logger.info("=" * 60)
        
        return True, data
        
    except Exception as e:
        logger.error(f"\n❌ EXTRACTION TEST FAILED")
        logger.error(f"Error: {type(e).__name__}: {str(e)}")
        logger.error("=" * 60)
        return False, None

def test_ffmpeg_availability():
    """Test if FFmpeg is available on the system"""
    logger.info("\n" + "=" * 60)
    logger.info("FFmpeg Availability Test")
    logger.info("=" * 60)
    
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            logger.info(f"✅ FFmpeg is installed")
            logger.info(f"   {version_line}")
            logger.info("=" * 60)
            return True
        else:
            logger.error(f"❌ FFmpeg not available")
            logger.error("=" * 60)
            return False
            
    except FileNotFoundError:
        logger.error(f"❌ FFmpeg not found in PATH")
        logger.error("   Please install FFmpeg: https://ffmpeg.org/download.html")
        logger.error("=" * 60)
        return False
    except Exception as e:
        logger.error(f"❌ Error checking FFmpeg: {str(e)}")
        logger.error("=" * 60)
        return False

def test_youtube_dl_availability():
    """Test if yt-dlp is properly installed"""
    logger.info("\n" + "=" * 60)
    logger.info("yt-dlp Installation Test")
    logger.info("=" * 60)
    
    try:
        import yt_dlp as yt_dlp_module
        logger.info(f"✅ yt-dlp is installed")
        logger.info(f"   Version: {yt_dlp_module.version.__version__}")
        logger.info("=" * 60)
        return True
    except ImportError:
        logger.error("❌ yt-dlp is not installed")
        logger.error("   Run: pip install yt-dlp")
        logger.error("=" * 60)
        return False

def main():
    """Run all tests"""
    logger.info("\n🎵 YOUTUBE AUDIO TEST SUITE\n")
    
    tests_results = []
    
    # Test 1: Check yt-dlp
    logger.info("Test 1/3: Checking yt-dlp installation...")
    test1_pass = test_youtube_dl_availability()
    tests_results.append(("yt-dlp Installation", test1_pass))
    
    # Test 2: Check FFmpeg
    logger.info("Test 2/3: Checking FFmpeg installation...")
    test2_pass = test_ffmpeg_availability()
    tests_results.append(("FFmpeg Availability", test2_pass))
    
    # Test 3: Extract YouTube audio
    logger.info("Test 3/3: Extracting YouTube audio...")
    test3_pass, data = test_youtube_extraction()
    tests_results.append(("YouTube Audio Extraction", test3_pass))
    
    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("📊 TEST SUMMARY")
    logger.info("=" * 60)
    
    for test_name, result in tests_results:
        status = "✅ PASS" if result else "❌ FAIL"
        logger.info(f"{status} - {test_name}")
    
    all_passed = all(result for _, result in tests_results)
    
    logger.info("=" * 60)
    if all_passed:
        logger.info("🎉 ALL TESTS PASSED - Ready to play YouTube audio!")
    else:
        logger.info("⚠️  Some tests failed - Check errors above")
    logger.info("=" * 60 + "\n")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
