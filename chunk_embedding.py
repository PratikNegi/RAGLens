import requests
import os
import json
import pandas as pd

def get_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

jsons = os.listdir("jsons")
embed = []

chunk_id = 0
for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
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
# print(df)

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
incoming_query = input("Ask a Question: ")
question_embedding = get_embedding([incoming_query])[0] 


# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)

similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
print(similarities)
top_results = 3
max_indx = similarities.argsort()[::-1][0:top_results]
print(max_indx)
new_df = df.loc[max_indx] 
print(new_df[["title", "number", "text"]])





