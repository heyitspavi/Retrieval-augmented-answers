# Document Question Answering using Retrieval-Augmented Generation (RAG)

## 1. Project overview
This beginner-friendly project answers questions using information found in documents uploaded by the user. It does not answer from general model memory. It extracts text, splits it into chunks, converts chunks into embeddings, retrieves the most relevant passages, and displays those passages with their file names and PDF page numbers when available.

## 2. Features
- Upload PDF, TXT, and DOCX files.
- Extract document text.
- Split text into overlapping chunks.
- Create vector embeddings using Sentence Transformers.
- Retrieve relevant passages using cosine similarity.
- Display retrieved passages as the answer and show their source.
- Return an honest "I couldn't find this information in the provided documents" response when no passage meets the similarity threshold.

## 3. Technologies
- Python
- Streamlit
- Sentence Transformers (`all-MiniLM-L6-v2`)
- NumPy
- pypdf
- python-docx

## 4. Project workflow
1. Document upload: user uploads PDF/TXT/DOCX files.
2. Text extraction: text is extracted from each file.
3. Chunking: text is split into chunks of 850 characters with 120-character overlap.
4. Embedding: each chunk is converted into a numerical vector.
5. Retrieval: the question is embedded and compared with document vectors using cosine similarity.
6. Answer and citation: the top relevant passages are displayed with source filename and page number.
7. No-answer handling: if no result reaches the similarity threshold, the app says the answer was not found.

## 5. Setup and execution
Install Python 3.10 or newer.

Open a terminal in this project folder and run:

    python -m venv .venv

Activate the environment:
- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Install libraries:

    pip install -r requirements.txt

Start the app:

    streamlit run app.py

The app opens in your browser. The first run downloads the embedding model, so internet access is required initially.

## 6. Test the application
1. Upload a document that contains a clearly stated fact.
2. Ask a question whose answer is written in that document.
3. Check that the matching passage and source filename are shown.
4. Ask a question that is not answered in the uploaded document.
5. Check that the app displays the not-found response.

## 7. Limitations
- Scanned PDFs may not contain selectable text; apply OCR before uploading.
- Retrieval quality depends on document wording, chunk size and similarity threshold.
- The current version displays retrieved passages as a grounded, passage-based answer rather than using a separate generative LLM. This design helps prevent unsupported answers and keeps the evidence visible.
- Documents are processed in the running app session; this starter project does not permanently store uploaded files or embeddings.

## 8. Future improvements
- Add OCR support for scanned PDFs.
- Add persistent vector storage such as FAISS or Chroma.
- Add a local or hosted language model to summarize retrieved passages while enforcing source-grounding.
- Add download of answers and citations.

## 9. Repository contents
- `app.py` - Streamlit application
- `requirements.txt` - Python dependencies
- `README.md` - project documentation
- `documents/sample_notes.txt` - sample document for testing
- `.gitignore` - files excluded from Git

## 10. References
- Sentence Transformers: https://www.sbert.net/
- Streamlit: https://docs.streamlit.io/
- pypdf: https://pypdf.readthedocs.io/
- Python: https://docs.python.org/3/
