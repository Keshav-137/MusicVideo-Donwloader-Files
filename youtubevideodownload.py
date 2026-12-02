from yt_dlp import YoutubeDL
import os

# ---------- CHANGE DOWNLOAD PATH HERE ----------
DOWNLOAD_PATH = "E:/YouTube_Videos"   # <-- CHANGE ONLY THIS
# -----------------------------------------------

# Create folder if it doesn't exist
os.makedirs(DOWNLOAD_PATH, exist_ok=True)

url = input("Enter YouTube video URL: ")

ydl_opts = {
    # QUALITY OPTIONS (change easily)
    # 'best'               -> highest quality
    # 'best[height<=1080]' -> 1080p
    # 'best[height<=720]'  -> 720p
    # 'best[height<=480]'  -> 480p
    # 'best[height<=360]'  -> low quality
    'format': 'best[height<=1080]',   # CHANGE QUALITY HERE

    # Save file in selected path
    'outtmpl': os.path.join(DOWNLOAD_PATH, '%(title)s.%(ext)s'),

    # Keep partial files so rerunning the URL resumes an interrupted download
    'continuedl': True,

    'merge_output_format': 'mp4',
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("Video download completed.")
