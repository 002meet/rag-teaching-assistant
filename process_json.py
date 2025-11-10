import requests
import json
import pandas as pd
import joblib
import os

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post(
        "http://localhost:11434/api/embed", 
        json = {
            "model": "bge-m3",
            "input": text_list
            })
    
    embedding = r.json()['embeddings']
    return embedding

jsons = os.listdir("jsons")
chunk_id = 0
my_list = []

for json_file in jsons:
    with open(f"jsons/{json_file}", "r") as f:
        content = json.load(f)

    print(f"Creating Embedding for {json_file}...")
    
    text = [c['text'] for c in content['chunks']]
    embeddings = create_embedding(text)

    for i, chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_list.append(chunk)
    # break

df = pd.DataFrame.from_records(my_list)

# print(df)
# df.to_csv('output.csv', index = False)

# Save this DataFrame Using Joblib
joblib.dump(df, "embedding.joblib")
print("DataFrame Saved Successfully !!! ")
