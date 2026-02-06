import json
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

INPUT_FILE = "data/chunks.json"
OUTPUT_FILE = "data/chunks_embedded.json"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

# =========================
# LOAD MODEL
# =========================
print("Carregando modelo de embeddings...")
model = SentenceTransformer(MODEL_NAME)
print("Modelo carregado.")

# =========================
# LOAD CHUNKS
# =========================
chunks = []

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        data = json.loads(line)
        data["id"] = i
        chunks.append(data)

print(f"Total de chunks: {len(chunks)}")

# =========================
# EMBEDDING
# =========================
print("Gerando embeddings...")

texts = [c["text"] for c in chunks]

embeddings = model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True,
    normalize_embeddings=True
)

# =========================
# SAVE COMBINED JSON
# =========================
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for chunk, emb in zip(chunks, embeddings):
        chunk["embedding"] = emb.tolist()
        f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

print("Arquivo final gerado com sucesso!")
print(f"→ {OUTPUT_FILE}")
