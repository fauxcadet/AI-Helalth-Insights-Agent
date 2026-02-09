import faiss
import numpy as np
from .embedder import embed_texts


class VectorStore:
    def __init__(self):
        self.index = None
        self.texts = []

    def build(self, chunks):
        self.texts = chunks

        embeddings = embed_texts(chunks)
        embeddings = np.array(embeddings).astype("float32")

        dim = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

    def search(self, query, k=3):
        query_vec = embed_texts([query]).astype("float32")

        distances, indices = self.index.search(query_vec, k)

        results = [self.texts[i] for i in indices[0]]

        return "\n".join(results)
