import requests
import yt_dlp
import re
import os

# 🔥 PASTE YOUR SPOTIFY PLAYLIST LINK HERE
SPOTIFY_URL = "https://open.spotify.com/playlist/0i2S0eEdftTrmLKueMWUKX?si=c3c77d534f694ba4"

# 🔥 DEFINE BASE DOWNLOAD PATH
BASE_DOWNLOAD_PATH = r"E:\Projects\YouTubeDownload\Downloads"


def extract_playlist_id(url):
    match = re.search(r"playlist/([a-zA-Z0-9]+)", url)
    return match.group(1) if match else None


def get_playlist_name_and_tracks(playlist_id):
    api_url = f"https://open.spotify.com/embed/playlist/{playlist_id}"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(api_url, headers=headers)

    if response.status_code != 200:
        print("❌ Failed to fetch playlist.")
        return None, []

    name_match = re.search(r'"title":"(.*?)"', response.text)
    playlist_name = name_match.group(1) if name_match else "Spotify_Playlist"
    playlist_name = re.sub(r'[\\/*?:"<>|]', "", playlist_name)

    pattern = r'"title":"(.*?)","subtitle":"(.*?)"'
    matches = re.findall(pattern, response.text)

    songs = []
    for title, artist in matches:
        songs.append(f"{title} {artist}")

    return playlist_name, list(set(songs))


# 🔥 SMART PROGRESS HOOK
def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', 'N/A')
        total = d.get('_total_bytes_str', '')
        print(f"\r⬇ {percent} | {speed} | {total}", end='')
    elif d['status'] == 'finished':
        print(" ✅ Done")


def download_song(query, path, index, total):
    print(f"\n[{index}/{total}] 🎵 {query}")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(path, '%(title)s.%(ext)s'),
        'progress_hooks': [progress_hook],
        'noplaylist': True,
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch1:{query}"])


def main():
    print("========= Spotify → YouTube Smart Downloader =========\n")

    playlist_id = extract_playlist_id(SPOTIFY_URL)

    if not playlist_id:
        print("❌ Invalid Spotify link.")
        return

    print("🔎 Fetching playlist details...\n")
    playlist_name, songs = get_playlist_name_and_tracks(playlist_id)

    if not songs:
        print("❌ No songs found.")
        return

    final_path = os.path.join(BASE_DOWNLOAD_PATH, playlist_name)

    if not os.path.exists(final_path):
        os.makedirs(final_path)
        print(f"📁 Folder created: {final_path}")

    print(f"\n🎶 Found {len(songs)} songs.\n")

    for i, song in enumerate(songs, start=1):
        download_song(song, final_path, i, len(songs))

    print("\n🔥 All downloads completed successfully!")


if __name__ == "__main__":
    main()