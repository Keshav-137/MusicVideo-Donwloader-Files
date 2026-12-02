from yt_dlp import YoutubeDL
import os
import sys

# Download folder
DOWNLOAD_PATH = r"E:\Projects\YouTubeDownload\Downloads"
os.makedirs(DOWNLOAD_PATH, exist_ok=True)

# Enter YouTube video URL
url = input("Enter YouTube video URL: ")

ydl_opts = {
    # ---------------- QUALITY OPTIONS ----------------
    # RECOMMENDED FORMATS (video + audio):
    #
    # 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best' 
    #   → Best MP4 video + best audio, merged (RECOMMENDED)
    #
    # 'bestvideo+bestaudio/best'
    #   → Absolute best quality (any format), merged
    #
    # SPECIFIC RESOLUTIONS (with best audio):
    # 'bestvideo[height<=2160]+bestaudio/best[height<=2160]' → 4K (2160p)
    # 'bestvideo[height<=1440]+bestaudio/best[height<=1440]' → 2K (1440p)
    # 'bestvideo[height<=1080]+bestaudio/best[height<=1080]' → Full HD (1080p)
    # 'bestvideo[height<=720]+bestaudio/best[height<=720]'   → HD (720p)
    # 'bestvideo[height<=480]+bestaudio/best[height<=480]'   → SD (480p)
    # 'bestvideo[height<=360]+bestaudio/best[height<=360]'   → Low (360p)
    #
    # AUDIO ONLY:
    # 'bestaudio/best' → Best audio quality
    #
    # FILE SIZE LIMITS:
    # 'bestvideo[filesize<100M]+bestaudio/best' → Video under 100MB
    #
    # -------------------------------------------------

    'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',

    # Save downloads in the configured folder
    'outtmpl': os.path.join(DOWNLOAD_PATH, '%(title)s.%(ext)s'),

    # Force MP4 output
    'merge_output_format': 'mp4',

    # Retry settings (fix timeout crash)
    'retries': 10,
    'fragment_retries': 10,
    'continuedl': True,

    # Timeout settings
    'socket_timeout': 30,

    # Ignore errors so script doesn't crash
    'ignoreerrors': True,

    # Better compatibility
    'noplaylist': True,
}

try:
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("Download completed.")

except Exception as e:
    print("Download failed but program did not crash.")
    print("Error:", e)
    sys.exit(0)