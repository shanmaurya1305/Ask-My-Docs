
from retriever import search
from reranker import rerank
from generator import generate_answer

def rag_pipeline(query, index, chunks):
    
    retrieved = search(query, index, chunks, k=10)
    ranked = rerank(query, retrieved)
    top_context = "\n".join(ranked[:4])

    answer = generate_answer(query, top_context)

    return answer, ranked[:4]