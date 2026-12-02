import subprocess
import os
import shutil
from pathlib import Path

# ====== CHANGE THESE FILE NAMES ======
folder = os.path.dirname(os.path.abspath(__file__))
video_file = os.path.join(folder, "Kahaani 2： Durga Rani Singh ｜ Vidya Balan, Arjun Rampal ｜ Sujoy Ghosh (Boundscript) [WWBhfdaRfro].f399.mp4")
audio_file = os.path.join(folder, "Kahaani 2： Durga Rani Singh ｜ Vidya Balan, Arjun Rampal ｜ Sujoy Ghosh (Boundscript) [WWBhfdaRfro].f251.webm")

# Output file
output_file = os.path.join(folder, "Kahaani 2： Durga Rani Singh ｜ Vidya Balan, Arjun Rampal ｜ Sujoy Ghosh (Boundscript) [WWBhfdaRfro] Final.mp4")

# Check files
if not os.path.exists(video_file):
    print("❌ Video file not found:", video_file)
    exit()

if not os.path.exists(audio_file):
    print("❌ Audio file not found:", audio_file)
    exit()

print("Combining video + audio...")

ffmpeg = shutil.which("ffmpeg")
if ffmpeg is None:
    winget_root = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    matches = list(winget_root.glob("Gyan.FFmpeg.Shared_*/*/bin/ffmpeg.exe"))
    ffmpeg = str(matches[0]) if matches else None

if ffmpeg is None:
    print("❌ ffmpeg was not found. Install ffmpeg and add it to PATH, then run this script again.")
    exit()

command = [
    ffmpeg,
    "-i", video_file,
    "-i", audio_file,
    "-map", "0:v:0",
    "-map", "1:a:0",
    "-c:v", "copy",
    "-c:a", "aac",
    "-shortest",
    output_file
]

result = subprocess.run(command)
if result.returncode != 0:
    print("\n❌ ffmpeg failed; the output file was not created.")
    exit(result.returncode)

print("\n✅ Done!")
print("Output:", output_file)