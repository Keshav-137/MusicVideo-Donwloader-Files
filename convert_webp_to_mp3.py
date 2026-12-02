import os
import subprocess

root_folder = r"E:\Music\Marathi Ajay Atul"

for root, dirs, files in os.walk(root_folder):
    for file in files:
        if file.lower().endswith(".mp3"):
            mp3_path = os.path.join(root, file)
            temp_path = os.path.join(root, "temp_" + file)

            print("Compressing:", mp3_path)

            command = [
                "ffmpeg",
                "-i", mp3_path,
                "-map", "0:a",
                "-codec:a", "libmp3lame",
                "-q:a", "2",
                "-y",
                temp_path
            ]

            subprocess.run(command)

            # replace original file
            os.remove(mp3_path)
            os.rename(temp_path, mp3_path)

print("✅ Compression complete!")