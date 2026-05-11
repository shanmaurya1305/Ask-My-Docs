from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from ingestion.load_docs import load_text_files
from ingestion.chunk_docs import chunk_text

model = SentenceTransformer("all-MiniLM-L6-v2")

docs = load_text_files("data/raw_docs")

chunks = []
for doc in docs:
    chunks += chunk_text(doc["text"])

embeddings = model.encode(chunks)

dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

print("Index built successfully!")
print("Chunks:", len(chunks))