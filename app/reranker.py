from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query, chunks):
    pairs = [(query, chunk) for chunk in chunks]
    scores = model.predict(pairs)

    ranked = [chunk for _, chunk in sorted(zip(scores, chunks), reverse=True)]
    return ranked