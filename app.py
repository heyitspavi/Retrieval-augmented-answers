import re
from pathlib import Path

import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
from docx import Document

st.set_page_config(page_title="Document Q&A (RAG)", page_icon="📚", layout="wide")
st.title("📚 Document Question Answering using RAG")
st.write("Ask questions about your uploaded documents. Answers are based on retrieved passages, with source citations.")

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 850
CHUNK_OVERLAP = 120
TOP_K = 4
MIN_SIMILARITY = 0.30

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer(MODEL_NAME)

def read_uploaded_file(uploaded_file):
    """Extract text from supported file types."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages = []
        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append({"text": text, "page": page_number})
        return pages
    if name.endswith(".txt"):
        text = uploaded_file.getvalue().decode("utf-8", errors="ignore")
        return [{"text": text, "page": None}]
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        return [{"text": text, "page": None}]
    raise ValueError("Unsupported file. Upload PDF, TXT, or DOCX.")

def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into overlapping chunks so context is not cut abruptly."""
    text = clean_text(text)
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start = end - overlap
    return chunks

def build_passages(files):
    passages = []
    for uploaded_file in files:
        pages = read_uploaded_file(uploaded_file)
        for page_data in pages:
            for chunk_number, chunk in enumerate(chunk_text(page_data["text"]), start=1):
                passages.append({
                    "text": chunk,
                    "source": uploaded_file.name,
                    "page": page_data["page"],
                    "chunk": chunk_number
                })
    return passages

def retrieve(question, passages, embeddings, model):
    query_embedding = model.encode([question], normalize_embeddings=True)[0]
    scores = np.dot(embeddings, query_embedding)
    best_indices = np.argsort(scores)[::-1][:TOP_K]
    results = []
    for index in best_indices:
        score = float(scores[index])
        if score >= MIN_SIMILARITY:
            result = dict(passages[index])
            result["score"] = score
            results.append(result)
    return results

with st.sidebar:
    st.header("How to use")
    st.markdown("1. Upload PDF, TXT or DOCX files.\\n2. Wait for indexing.\\n3. Ask a question.\\n4. Read the answer and source passages.")
    st.caption("The first run downloads the embedding model. Internet is needed once.")

uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "txt", "docx"],
    accept_multiple_files=True
)

if uploaded_files:
    try:
        with st.spinner("Reading and splitting documents..."):
            passages = build_passages(uploaded_files)
        if not passages:
            st.warning("No readable text was found. Scanned PDFs may need OCR before uploading.")
            st.stop()

        with st.spinner("Creating embeddings for document chunks..."):
            model = load_embedding_model()
            passage_texts = [p["text"] for p in passages]
            embeddings = model.encode(
                passage_texts,
                normalize_embeddings=True,
                show_progress_bar=False
            )

        st.success(f"Indexed {len(passages)} text chunks from {len(uploaded_files)} document(s).")
        question = st.text_input("Ask a question from your documents", placeholder="Example: What are the main objectives?")
        if question.strip():
            with st.spinner("Searching relevant passages..."):
                results = retrieve(question, passages, embeddings, model)

            st.subheader("Answer")
            if not results:
                st.warning("I couldn't find this information in the provided documents. Try rephrasing the question or uploading a relevant document.")
            else:
                st.write("The following answer is based only on the retrieved passages from your uploaded documents:")
                for i, item in enumerate(results, start=1):
                    st.markdown(f"**{i}. {item['text']}**")
                st.caption("This is a passage-based answer. The system does not invent information beyond the retrieved text.")

                st.subheader("Retrieved sources")
                for i, item in enumerate(results, start=1):
                    page_text = f", page {item['page']}" if item["page"] else ""
                    with st.expander(f"Source {i}: {item['source']}{page_text} | similarity {item['score']:.3f}"):
                        st.write(item["text"])
                        st.caption(f"File: {item['source']} | Chunk: {item['chunk']}{page_text}")
    except Exception as error:
        st.error(f"Something went wrong: {error}")
else:
    st.info("Upload at least one document to begin.")
