
from yt_dlp import YoutubeDL
import os
import re
import json

# ==========================================
# CONFIGURATION
# ==========================================

# TXT file containing YouTube links
URL_FILE = r"E:\Projects\YouTubeDownload\Songs.txt"

# MP3 download folder
DOWNLOAD_PATH = r"E:\Projects\YouTubeDownload\Downloads"

# FFmpeg location
FFMPEG_PATH = (
    r"C:\Users\Keshav\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.0.2-full_build\bin"
)

os.makedirs(DOWNLOAD_PATH, exist_ok=True)


# ==========================================
# READ YOUTUBE LINKS FROM TXT FILE
# ==========================================

def read_urls():

    if not os.path.isfile(URL_FILE):
        print(f"TXT file not found: {URL_FILE}")
        return []

    urls = []

    with open(URL_FILE, "r", encoding="utf-8-sig") as file:
        for line in file:

            line = line.strip()

            if not line or line.startswith("#"):
                continue

            match = re.search(
                r'https?://(?:www\.)?(?:youtube\.com|youtu\.be)/[^\s]+',
                line
            )

            if match:
                urls.append(match.group(0).rstrip(".,;"))

    # Remove duplicate URLs
    return list(dict.fromkeys(urls))


# ==========================================
# LOAD ALREADY DOWNLOADED VIDEO IDS
# ==========================================

def get_downloaded_ids():

    downloaded = set()

    for filename in os.listdir(DOWNLOAD_PATH):

        if filename.endswith(".info.json"):

            path = os.path.join(DOWNLOAD_PATH, filename)

            try:
                with open(path, "r", encoding="utf-8") as file:
                    info = json.load(file)

                video_id = info.get("id")

                if video_id:
                    downloaded.add(str(video_id))

            except Exception:
                pass

    return downloaded


# ==========================================
# YT-DLP OPTIONS
# ==========================================

ydl_opts = {

    'format': 'bestaudio/best',

    'outtmpl': os.path.join(
        DOWNLOAD_PATH,
        '%(title)s [%(id)s].%(ext)s'
    ),

    'ffmpeg_location': FFMPEG_PATH,

    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '160',
    }],

    # Save video metadata
    'writeinfojson': True,

    'extractor_args': {
        'youtube': {
            'player_client': ['android', 'web'],
        }
    },

    'http_headers': {
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 '
            '(KHTML, like Gecko) '
            'Chrome/153.0.0.0 Safari/537.36'
        )
    },

    'retries': 10,
    'fragment_retries': 10,
    'continuedl': True,

    # Ignore individual download errors
    'ignoreerrors': True,

    'nocheckcertificate': True,
}


# ==========================================
# MAIN DOWNLOAD FUNCTION
# ==========================================

def main():

    urls = read_urls()

    if not urls:
        print("\nNo YouTube URLs found in TXT file!")
        return

    downloaded_ids = get_downloaded_ids()

    total = len(urls)

    success = 0
    skipped = 0
    failed = 0

    print("\n======================================")
    print("       YOUTUBE MP3 DOWNLOADER")
    print("======================================")

    print(f"TXT File      : {URL_FILE}")
    print(f"Download Path : {DOWNLOAD_PATH}")
    print(f"Total Links   : {total}")

    with YoutubeDL(ydl_opts) as ydl:

        for index, url in enumerate(urls, start=1):

            print("\n--------------------------------------")
            print(f"Processing {index}/{total}")
            print(f"URL: {url}")

            try:

                # Get video information
                info = ydl.extract_info(
                    url,
                    download=False
                )

                if not info:
                    failed += 1
                    continue

                video_id = str(info.get("id", ""))
                title = info.get("title", "Unknown")

                print(f"Song: {title}")

                # Check duplicate
                if video_id in downloaded_ids:

                    print("SKIPPED: Already downloaded")
                    skipped += 1
                    continue

                # Download audio
                print("Downloading MP3...")

                result = ydl.download([url])

                if result == 0:

                    print("SUCCESS: Download completed")
                    success += 1

                    downloaded_ids.add(video_id)

                else:

                    print("FAILED: Download unsuccessful")
                    failed += 1

            except Exception as e:

                print(f"ERROR: {e}")
                failed += 1

    # ======================================
    # FINAL SUMMARY
    # ======================================

    print("\n======================================")
    print("          DOWNLOAD SUMMARY")
    print("======================================")

    print(f"Total Links : {total}")
    print(f"Downloaded  : {success}")
    print(f"Skipped     : {skipped}")
    print(f"Failed      : {failed}")

    print("\nAll processing completed!")
    print(f"MP3 Files Location: {DOWNLOAD_PATH}")


# ==========================================
# EXECUTION
# ==========================================

if __name__ == "__main__":

    main()
