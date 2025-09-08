# Discord Music Bot

A Discord bot for playing music from YouTube and Spotify with queue management, interactive controls, and straightforward deployment options.

## Features

- Play tracks and playlists from YouTube and Spotify
- Queue management: add, remove, reorder, shuffle, and loop
- Playback controls: play, pause, resume, skip, stop, volume
- Rich embeds with track information
- Slash commands and traditional prefix commands
- Docker support for long-running deployments

## Prerequisites

- Python 3.8 or newer
- FFmpeg installed and available on the system PATH (required for audio)
- A Discord bot token
- Optional: Spotify API credentials for Spotify lookup features

## Quick Start (local)

1. Clone the repository and enter the folder:

```bash
git clone https://github.com/Karunesh-18/MUSICBOT.git
cd MUSICBOT
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the example environment file and add your credentials:

```bash
copy .env.example .env
# Edit .env and set DISCORD_TOKEN (and Spotify creds if used)
```

4. Run the bot:

```bash
python discord_music_bot.py
```

## Docker (recommended for servers)

Build and run with Docker Compose:

```bash
copy .env.example .env
# Edit .env with your credentials
docker compose up -d --build
docker compose logs -f
```

The compose setup installs required system libraries (ffmpeg, libopus) and uses a restart policy so the bot restarts automatically if it exits.

## Commands (examples)

- `!join` — Join the caller's voice channel
- `!leave` — Leave the voice channel
- `!play <query|url>` — Play a track or playlist
- `!pause` / `!resume` — Pause or resume playback
- `!skip` — Skip the current track
- `!stop` — Stop playback and clear the queue
- `!queue` — Display the current queue
- `!remove <position>` — Remove a track from the queue
- `!nowplaying` — Show currently playing track
- `!volume <0-100>` — Set playback volume

Refer to the code for full command names and any slash-command aliases.

## Environment Variables

| Variable | Description | Required |
|---|---:|:---:|
| DISCORD_TOKEN | Discord bot token | Yes |
| SPOTIFY_CLIENT_ID | Spotify API client ID | No |
| SPOTIFY_CLIENT_SECRET | Spotify API client secret | No |

## Troubleshooting

- Ensure `ffmpeg` is installed and accessible from the PATH.
- Verify your `DISCORD_TOKEN` is correct and the bot has requisite permissions.
- If Spotify features fail, confirm Spotify credentials and scopes.
- For Docker issues, inspect logs with `docker compose logs -f` and check `docker compose ps`.

## Contributing

Contributions are welcome. Please open issues or pull requests with clear descriptions of changes.

## License

MIT
