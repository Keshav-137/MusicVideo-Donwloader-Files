from yt_dlp import YoutubeDL
import os

DOWNLOAD_PATH = r"E:\Projects\YouTubeDownload\Downloads"
os.makedirs(DOWNLOAD_PATH, exist_ok=True)

# Paste your link here
url = "https://youtu.be/fpFJ2rWNu9M"

ydl_opts = {
    'format': 'bestaudio/best',

    'outtmpl': os.path.join(DOWNLOAD_PATH, '%(title)s.%(ext)s'),

    # Convert to OPUS (best size vs quality)
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '160',  # High quality but small size
    }],
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("🎵 Audio downloaded in high quality (small size OPUS)!")