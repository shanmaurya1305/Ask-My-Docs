from ingestion.load_docs import load_text_files
from ingestion.chunk_docs import chunk_text

docs = load_text_files("data/raw_docs")

all_chunks = []

for doc in docs:
    chunks = chunk_text(doc["text"])
    all_chunks.extend(chunks)

print("Total chunks:", len(all_chunks))
print("Sample chunk:", all_chunks[:2])