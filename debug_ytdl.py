import yt_dlp, subprocess

URL = "https://youtu.be/1qdxE_noJis"

# Test all working combinations
configs = [
    ("default client + m3u8", {
        'format': 'bestaudio[protocol=m3u8_native]/bestaudio[protocol=m3u8]/bestaudio[ext=m4a]/bestaudio',
        'quiet': True, 'no_warnings': True, 'nocheckcertificate': True,
    }),
    ("default client + m4a fallback no filter", {
        'format': 'bestaudio[ext=m4a]/bestaudio',
        'quiet': True, 'no_warnings': True, 'nocheckcertificate': True,
    }),
    ("default client no format filter", {
        'format': 'bestaudio',
        'quiet': True, 'no_warnings': True, 'nocheckcertificate': True,
    }),
]

for name, opts in configs:
    print(f"\n{'='*50}\n{name}\n{'='*50}")
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(URL, download=False)
            if 'entries' in info:
                info = info['entries'][0]

            stream_url = info.get('url', '')
            headers = info.get('http_headers', {})
            header_str = ''.join(f"{k}: {v}\r\n" for k, v in headers.items())

            print(f"Format: {info.get('format')} | Protocol: {info.get('protocol')} | Ext: {info.get('ext')}")

            r = subprocess.run(
                ['ffprobe', '-v', 'error', '-headers', header_str,
                 '-show_entries', 'stream=codec_name,codec_type',
                 '-of', 'json', '-i', stream_url],
                capture_output=True, text=True, timeout=15
            )
            if r.returncode == 0 and 'audio' in r.stdout:
                print(f"✅ WORKS! ffprobe can open stream")
            else:
                print(f"❌ FAILS: {r.stderr[:150]}")
    except Exception as e:
        print(f"❌ ERROR: {e}")
