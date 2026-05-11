import streamlit as st
import faiss
import pickle

from rag_pipeline import rag_pipeline

# -------- LOAD DATA (ONLY ONCE) --------
@st.cache_resource
def load_data():
    index = faiss.read_index("embeddings/faiss.index")

    with open("data/processed/chunks.pkl", "rb") as f:
        chunks = pickle.load(f)

    return index, chunks


index, chunks = load_data()

# -------- UI --------
st.title("📚 Ask My Docs (RAG System)")

query = st.text_input("Ask a question")

if query:
    answer, sources = rag_pipeline(query, index, chunks)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Sources")
    for s in sources:
        st.write("-", s[:200])