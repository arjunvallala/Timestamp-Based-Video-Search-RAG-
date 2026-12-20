import moviepy
from moviepy import VideoFileClip
import os

# Folder containing videos
input_folder = "Videos"

# Folder to save mp3 files
output_folder = "Audios"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in Videos folder
for file in os.listdir(input_folder):
    if file.endswith(".mp4"):   # process only mp4 files
        
        video_path = os.path.join(input_folder, file)
        audio_path = os.path.join(output_folder, file.replace(".mp4", ".mp3"))

        print(f"Converting: {file}")

        video = VideoFileClip(video_path)
        audio = video.audio
        audio.write_audiofile(audio_path)

        video.close()
        audio.close()

print("✅ All files converted!")