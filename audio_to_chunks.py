import whisper
import os
import json

model = whisper.load_model("base")

audio_folder = "/content/drive/MyDrive/Audio"

audios = os.listdir(audio_folder)

for audio in audios:
    audio_path = os.path.join(audio_folder, audio)  # ✅ FIX

    number = audio.split(".")[0]
    title = audio.split(".")[1][:-4]

    result = model.transcribe(audio_path, language="hi", task="translate")

    chunks = []
    for segment in result["segments"]:
        chunks.append({
            "number": number,
            "title": title,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"]
        })

    chunks_metadata = {
        "chunks": chunks,
        "text": result["text"]
    }

    with open(f"JSON/{audio}.json", "w") as f:
        json.dump(chunks_metadata, f)