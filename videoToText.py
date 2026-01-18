from faster_whisper import WhisperModel

model = WhisperModel("small", compute_type="int8")

segments, info = model.transcribe(
    "IMG_9712.MP4", # path to your video file
    language="en" # specify the language like English or any other
)

for segment in segments:
    print(segment.text)


with open("output.txt", "w", encoding="utf-8") as f:
    for segment in segments:
        f.write(segment.text + "\n")
