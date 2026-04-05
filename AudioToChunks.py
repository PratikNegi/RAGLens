import os
import json
import whisper

model = whisper.load_model("large-v2") 
audios = os.listdir("audio")
os.makedirs("jsons", exist_ok = True)
for audio in audios :
    number = audio.split(" ")[0]
    title = audio.split(" ")[1].split(".")[0]
    result = model.transcribe(audio = f"audio/{audio}", 
                              task = "transcribe",
                              word_timestamps = False,
                              fp16 = False)
    print(number, " ", title)

    chunks = []
    chunks.append(result["text"])
    for segment in result["segments"]:
        chunks.append({"start": segment["start"], "end": segment["end"], "text": segment["text"]})
    
    with open(f"jsons/{number}-{title}.json", "w") as f:
        json.dump(chunks, f)