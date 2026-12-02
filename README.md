# YouTube Download Scripts

This folder contains standalone scripts for downloading YouTube videos and audio, downloading Spotify playlist tracks through YouTube search, and processing media files.

## Setup

Install the Python dependencies:

```powershell
py -m pip install yt-dlp requests
```

Install FFmpeg and make it available on `PATH`. Some scripts also define an `FFMPEG_PATH` constant; update that value if FFmpeg is installed elsewhere.

## Download location

The download scripts save files under:

```text
E:\Projects\YouTubeDownload\Downloads
```

The Spotify downloader creates a subfolder for each playlist. The scripts create their output folders when needed.

## Scripts

| Script | Purpose |
| --- | --- |
| `youtubevideodownload.py` | Prompts for a YouTube URL and downloads video up to 1080p. Interrupted downloads can resume when you run the same URL again. |
| `youTubeVideoDownloader.py` | Prompts for a YouTube URL and downloads video with audio up to 1080p. |
| `youtubeAudioDownloadMidQuality.py` | Downloads the YouTube URL configured in the script as MP3 audio. |
| `youtubeMusciAudioDownload.py` | Downloads the configured YouTube URL as MP3 audio. |
| `youtubmusicDownloadNotepadList.py` | Reads YouTube URLs from `Songs.txt` and downloads them as MP3 files. |
| `downloadspotify.py` | Reads a Spotify playlist and searches YouTube for its tracks, saving audio into a playlist subfolder. |
| `combine_formats_mp3_mp4.py` | Combines the configured video and audio files in `Downloads` into an MP4 file. |
| `convert_webp_to_mp3.py` | Re-encodes MP3 files in its configured music folder. It replaces the existing MP3 files, so back them up first. |

## Running a script

From this folder, run a script with Python, for example:

```powershell
py .\youtubevideodownload.py
```

Some scripts use URLs or input/output folders configured directly in the script. Edit those constants before running them if needed. The playlist downloader expects `Songs.txt` alongside the scripts.
