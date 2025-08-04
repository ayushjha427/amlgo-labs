from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
import os

# Load chunks
with open("chunks/chunks.json") as f:
    chunks = json.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(chunks)

# Create FAISS index
dimension = embeddings[0].shape[0]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# Save
faiss.write_index(index, "vectordb/index.faiss")
with open("vectordb/chunks.json", "w") as f:
    json.dump(chunks, f)
