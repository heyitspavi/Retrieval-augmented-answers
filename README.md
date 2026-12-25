# Retrieval-augmented-answers
# Retrieval-Augmented Generation (RAG) – Document Question Answering System

## 1. Project Overview

This project is a Document-Based Question Answering System using Retrieval-Augmented Generation (RAG).

The system allows users to upload their own documents and ask questions based on the uploaded content. It retrieves relevant information from the documents and displays the answer along with its source.

The main goal is to provide accurate, document-based answers instead of depending on the AI model's general knowledge.

## 2. Objectives

- To build a document-based question answering system.
- To extract text from PDF, TXT and DOCX files.
- To divide documents into smaller text chunks.
- To convert text chunks into numerical embeddings.
- To retrieve relevant passages based on user questions.
- To display answers with source citations.
- To provide an honest response when information is not available in the documents.

## 3. Technologies Used

- Python – Programming language.
- Streamlit – Web application development.
- Sentence Transformers – Text embedding generation.
- NumPy – Numerical calculations.
- PyPDF – PDF text extraction.
- Python-docx – Word document text extraction.

## 4. Key Features

### Document Upload
Users can upload PDF, TXT and DOCX documents.

### Text Extraction
The system extracts readable text from uploaded documents.

### Document Chunking
Extracted text is divided into smaller overlapping chunks to maintain context.

### Embedding Generation
Sentence Transformers converts each text chunk into a numerical vector representation.

### Information Retrieval
The system compares the question embedding with document embeddings using cosine similarity and retrieves the most relevant passages.

### Source Citations
Retrieved passages are displayed with the source filename and PDF page number when available.

### Honest Missing Information Response
If relevant information is not found, the system displays:

"I couldn't find this information in the provided documents."

## 5. Working Process

1. Upload documents.
2. Extract text from the uploaded files.
3. Split the text into smaller chunks.
4. Generate embeddings for each chunk.
5. Convert the user's question into an embedding.
6. Retrieve the most relevant document passages.
7. Display the retrieved passages with source details.
8. Show a not-found response when relevant information is unavailable.

## 6. System Architecture

**Document Upload → Text Extraction → Chunking → Embedding Generation → Similarity Search → Information Retrieval → Answer with Source Citation**

## 7. Installation and Execution

### Step 1: Install Python

Install Python 3.10 or a newer version.

### Step 2: Install Required Libraries

Open the terminal and execute:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

Execute the following command:

```bash
streamlit run app.py
```

### Step 4: Upload Documents

Open the application in your browser and upload PDF, TXT or DOCX files.

### Step 5: Ask Questions

Enter questions related to the uploaded documents and view the retrieved passages and their sources.

**Note:** Internet access is required during the first run to download the embedding model.

## 8. Expected Output

The application provides:

- Relevant answers from uploaded documents.
- Retrieved text passages.
- Source filenames.
- PDF page numbers when available.
- An honest response when the answer is not found.

## 9. Advantages

- Reduces the need to search documents manually.
- Provides document-based information.
- Shows supporting source passages.
- Helps users verify the retrieved information.
- Supports multiple document formats.
- Reduces unsupported answers by using a retrieval threshold.

## 10. Limitations

- Scanned PDFs may require OCR.
- Retrieval accuracy depends on document quality.
- Similarity thresholds may need adjustment.
- The current version displays retrieved passages directly instead of generating a separate LLM-written answer.
- Uploaded documents are not permanently stored.

## 11. Future Enhancements

- Add OCR support for scanned documents.
- Integrate a Large Language Model for answer generation.
- Add a vector database such as FAISS or Chroma.
- Support more document formats.
- Add chat history and downloadable answers.
- Improve retrieval accuracy.

## 12. Conclusion

The Retrieval-Augmented Generation (RAG) project demonstrates how artificial intelligence and information retrieval can be combined to build a document-based question answering system.

It extracts, chunks and embeds documents, retrieves relevant passages and displays answers with source citations. It also handles missing information honestly.

This project provides practical experience in Python, Natural Language Processing, embeddings and semantic search.

## 13. References

1. Sentence Transformers – https://www.sbert.net/
2. Streamlit Documentation – https://docs.streamlit.io/
3. NumPy Documentation – https://numpy.org/doc/
4. PyPDF Documentation – https://pypdf.readthedocs.io/
5. Python Documentation – https://docs.python.org/3/
