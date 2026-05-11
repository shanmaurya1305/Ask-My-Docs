import os
from ingestion.load_pdf import load_pdf

DATA_PATH = "data/raw_docs"

docs = []

for file in os.listdir(DATA_PATH):
    file_path = os.path.join(DATA_PATH, file)

    if file.endswith(".pdf"):
        text = load_pdf(file_path)
        docs.append({"text": text})

    elif file.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            docs.append({"text": f.read()})

from ingestion.chunk_docs import chunk_text
from ingestion.embed_docs import get_embeddings
import faiss
import numpy as np
import pickle
import os

# Paths
DATA_PATH = "data/raw_docs"
CHUNKS_PATH = "data/processed/chunks.pkl"
INDEX_PATH = "embeddings/faiss.index"

os.makedirs("data/processed", exist_ok=True)
os.makedirs("embeddings", exist_ok=True)

# 1. Load documents
# docs = load_text_files(DATA_PATH)

# 2. Create chunks
chunks = []
for doc in docs:
    chunks.extend(chunk_text(doc["text"]))

print(f"Total chunks: {len(chunks)}")

# 3. Create embeddings
embeddings = get_embeddings(chunks)

# 4. Build FAISS index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

# 5. Save index
faiss.write_index(index, INDEX_PATH)

# 6. Save chunks
with open(CHUNKS_PATH, "wb") as f:
    pickle.dump(chunks, f)

print("✅ Data preparation complete!")