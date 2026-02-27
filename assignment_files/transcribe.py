import os
os.environ["PATH"] += os.pathsep + r"C:\Users\seelan\Downloads\ffmpeg\bin"

import whisper

# Tell Python exactly where ffmpeg is
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"

model = whisper.load_model("base", device="cpu")

audio_path = "audio/sample_dictation.mp3"

result = model.transcribe(audio_path, fp16=False)

print(result["text"])

with open("transcript.txt", "w") as f:
    f.write(result["text"])