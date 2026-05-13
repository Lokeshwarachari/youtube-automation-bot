import whisper
import json

model = whisper.load_model("base")
result = model.transcribe(
    "C:/Users/Lokesh/output_audio.wav",
    word_timestamps=True,
    language="en"
)

words = []
for segment in result["segments"]:
    for word in segment["words"]:
        words.append({
            "word": word["word"].strip(),
            "start": word["start"],
            "end": word["end"]
        })

with open("C:/Users/Lokesh/word_timings.json", "w") as f:
    json.dump(words, f)

print(f"Done! {len(words)} words transcribed.")