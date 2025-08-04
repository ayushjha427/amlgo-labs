import faiss
import numpy as np
import json
from sentence_transformers import SentenceTransformer

class Retriever:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.read_index("vectordb/index.faiss")
        with open("vectordb/chunks.json") as f:
            self.chunks = json.load(f)

    def retrieve(self, query, top_k=3):
        query_vec = self.model.encode([query])
        scores, indices = self.index.search(np.array(query_vec), top_k)
        return [self.chunks[i] for i in indices[0]]
