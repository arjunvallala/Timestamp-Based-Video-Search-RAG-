import joblib
import pandas as pd
import numpy as np
import ast
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from llm_answering import llm_answer

# # Load data
df = joblib.load("vectors.joblib")


# 🔥 FIX HERE
df["embedding"] = df["embedding"].apply(ast.literal_eval)

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Query
query = input("Enter your query: ")
query_embedding = model.encode(query, convert_to_numpy=True)

# Convert to matrix
emb_matrix = np.vstack(df["embedding"])

# Compute similarity
cosine_values = cosine_similarity(emb_matrix, [query_embedding])
cosine_values = cosine_values.flatten()

# Top results
top_k = 3
top_indices = cosine_values.argsort()[::-1][:top_k]

# Show results
results = df.loc[top_indices[0]]

prompt = f"""
You are given multiple video segments.

Each segment contains:
- title
- start time (in seconds)
- end time (in seconds)
- text (spoken content)

Your task:
Find the segment that best answers the user's query.

Data:
{results[["title","start","end","text"]]}

User Query:
{query}

Instructions:
- Select the most relevant segment
- Return only:
  - title
  - start time
  - end time
  - short explanation (1–2 lines)

Answer:
"""

with open("prompt.txt","w") as f :
    f.write(prompt)

print(llm_answer())

