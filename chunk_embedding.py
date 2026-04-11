import requests
import os
import json
import pandas as pd
import joblib

def get_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

jsons = os.listdir("new_json")
embed = []

chunk_id = 0
for json_file in jsons:
    with open(f"new_json/{json_file}") as f:
        text = json.load(f)
    embedding  = get_embedding([c['text'] for c in text['chunks']])
    for i, chunk in enumerate(text['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embedding[i]

        embed.append(chunk)
        # print(embed, '\n')
        chunk_id += 1  
        # print(chunk, "\n")
    # break
df = pd.DataFrame.from_records(embed) 
joblib.dump(df, "embeddings.joblib")
# print(df)







