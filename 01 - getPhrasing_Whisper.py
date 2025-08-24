import whisper
import json

# Load Whisper model
model = whisper.load_model("medium")

# Transcribe with word-level timestamps, forcing English
result = model.transcribe(
    "C:\\temp\\theWorldBackwards.wav",
    word_timestamps=True,
    fp16=False,
    language="en"
)

# Save to JSON file so you can inspect later
with open("C:\\temp\\theWorldBackwards.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

