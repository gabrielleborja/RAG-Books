import json
import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

DATA_FILE = "data/chunks_embedded.json"
INDEX_FILE = "data/faiss.index"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

model = SentenceTransformer(MODEL_NAME)

chunks = []
embeddings = []

with open(DATA_FILE, "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        chunks.append(data)
        embeddings.append(data["embedding"])

X = np.array(embeddings).astype("float32")
dim = X.shape[1]

if os.path.exists(INDEX_FILE):
    print("Carregando índice FAISS existente...")
    index = faiss.read_index(INDEX_FILE)
else:
    print("Criando índice FAISS...")
    index = faiss.IndexFlatL2(dim)
    index.add(X)
    faiss.write_index(index, INDEX_FILE)
    print("Índice FAISS criado e salvo.")

def search(query: str, k: int = 5):
    q_emb = model.encode(query, normalize_embeddings=True)
    q_emb = np.array([q_emb]).astype("float32")

    D, I = index.search(q_emb, k)

    results = []
    for idx, dist in zip(I[0], D[0]):
        chunk = chunks[idx]
        results.append({
            "score": float(dist),
            "text": chunk["text"],
            "metadata": chunk["metadata"]
        })

    return results


