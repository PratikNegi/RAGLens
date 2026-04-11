import os
import json

files = os.listdir("jsons")
for file in files:
    with open(f"jsons/{file}") as f:
        content = json.load(f)
    
    chunks=content["chunks"]
    # l = len(chunks)
    result = []
    txt = []
    for i,chunk in enumerate(chunks):
        if (i%3==0):
            start = chunk["start"]
        txt.append(chunk["text"])
        if ((i+1)%3 == 0):
            dict = {}
            dict["number"] = chunk["number"]
            dict["title"] = chunk["title"]
            dict["start"] = start
            dict["end"] = chunk["end"]
            dict["text"] = " ".join(txt)
            result.append(dict)
            txt = []
    if txt:
        dict = {}
        dict["number"] = chunk["number"]
        dict["title"] = chunk["title"]
        dict["start"] = start
        dict["end"] = chunk["end"]
        dict["text"] = " ".join(txt)
        result.append(dict)
    new={ "chunks":result, "text": content["text"] }
    # content["text"] = result
    print(new)
    with open(f"new_json/{file}", "w") as f:
        json.dump(new, f)
