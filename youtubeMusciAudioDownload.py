from yt_dlp import YoutubeDL
import os

# ==============================
# Download folder
# ==============================
DOWNLOAD_PATH = r"E:\Projects\YouTubeDownload\Downloads"
os.makedirs(DOWNLOAD_PATH, exist_ok=True)


# ==============================
# YouTube URL
# ==============================
url = "https://youtu.be/eM2FzepIW4E"


# ==============================
# FFmpeg location
# ==============================
FFMPEG_PATH = (
    r"C:\Users\Keshav\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.0.2-full_build\bin"
)


# ==============================
# yt-dlp settings
# ==============================
ydl_opts = {

    # Best available audio
    'format': 'bestaudio/best',

    # Output filename
    'outtmpl': os.path.join(
        DOWNLOAD_PATH,
        '%(title)s.%(ext)s'
    ),

    # Tell yt-dlp where FFmpeg is
    'ffmpeg_location': FFMPEG_PATH,

    # Convert downloaded audio to MP3
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '160',
    }],

    # YouTube extractor settings
    'extractor_args': {
        'youtube': {
            'player_client': ['android', 'web'],
        }
    },

    # Browser-like User-Agent
    'http_headers': {
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 '
            '(KHTML, like Gecko) '
            'Chrome/153.0.0.0 Safari/537.36'
        )
    },

    # Retry failed downloads
    'retries': 10,

    # Ignore SSL certificate problems
    'nocheckcertificate': True,
}


# ==============================
# Download
# ==============================
try:

    print("🎵 Starting download...")
    print(f"📁 Output folder: {DOWNLOAD_PATH}")

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("\n✅ Download completed successfully!")
    print("🎵 Audio converted to MP3 (160 kbps)")
    print(f"📁 Saved in: {DOWNLOAD_PATH}")

except Exception as e:

    print("\n❌ Download failed!")
    print(f"Error: {e}")