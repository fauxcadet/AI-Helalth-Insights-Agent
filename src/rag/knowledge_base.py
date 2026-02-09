import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# -------------------------
# CONFIG
# -------------------------
INDEX_PATH = "src/rag/kb.index"
TEXT_PATH = "src/rag/kb_texts.pkl"


# -------------------------
# LOAD MODEL ONCE
# -------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")


# -------------------------
# CHUNKER
# -------------------------
def chunk_text(text, chunk_size=500, overlap=80):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


# -------------------------
# KNOWLEDGE BASE
# -------------------------
class KnowledgeBase:

    def __init__(self, folder="src/knowledge"):
        self.texts = []
        self.index = None

        # 🚀 FAST PATH
        if os.path.exists(INDEX_PATH) and os.path.exists(TEXT_PATH):
            self._load_index()
        else:
            self._build_new(folder)


    # -------------------------
    # BUILD ONCE
    # -------------------------
    def _build_new(self, folder):
        print("🔨 Building KB index (first time only)...")

        for file in os.listdir(folder):
            if file.endswith(".txt"):
                with open(os.path.join(folder, file), encoding="utf-8") as f:
                    content = f.read()
                    self.texts.extend(chunk_text(content))

        embeddings = model.encode(self.texts).astype("float32")

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

        # 🚀 SAVE
        faiss.write_index(self.index, INDEX_PATH)

        with open(TEXT_PATH, "wb") as f:
            pickle.dump(self.texts, f)

        print("✅ KB saved to disk")


    # -------------------------
    # LOAD FAST
    # -------------------------
    def _load_index(self):
        print("⚡ Loading cached KB index...")

        self.index = faiss.read_index(INDEX_PATH)

        with open(TEXT_PATH, "rb") as f:
            self.texts = pickle.load(f)


    # -------------------------
    # SEARCH
    # -------------------------
    def search(self, query, k=3):
        q = model.encode([query]).astype("float32")
        _, idx = self.index.search(q, k)

        return "\n".join([self.texts[i] for i in idx[0]])
