import os
import json
import pandas as pd
from sentence_transformers import SentenceTransformer

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

chunk_id = 0
dicts = []

# Correct path
json_files = os.listdir("JSON")

for json_file in json_files:
    with open(f"JSON/{json_file}", "r") as f:
        content = json.load(f)

    print(f"Creating embeddings for {json_file}")

    embeddings = model.encode(
        [c["text"] for c in content["chunks"]],
        convert_to_numpy=True
    )

    for i, chunk in enumerate(content["chunks"]):
        chunk["chunk_id"] = chunk_id
        chunk_id += 1

        chunk["embedding"] = embeddings[i].tolist()

        dicts.append(chunk)

# Create dataframe
df = pd.DataFrame(dicts)

pd.to_excel("Vectors.xlsx")