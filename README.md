# Python StackOverflow QA Assistant

This RAG application that answers Python-related questions using a Stack Overflow knowledge base.

## Project Overview

This project builds a complete end-to-end RAG pipeline over Stack Overflow Python questions and answers. The system retrieves the most relevant discussions from a prebuilt FAISS index and uses an LLM to generate a grounded answer based only on retrieved context.

The final API returns:

* the original question
* a grounded answer
* source titles, tags, and evidence snippets
* metadata info like time, source data

---

## Repository

```text
Python-StackOverflow-QA-Assistant
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── rag.py
│   ├── schemas.py
│   └── vectorstore.py
│
├── data/
│   └── filtered_python_data.csv
│
├── models/
│   └── faiss_sample_index/
│       ├── index.faiss
│       └── index.pkl
│
├── Research_notebooks/
│   ├── Dataset_Preparation.ipynb
│   └── LLM_RAG_Pipeline.ipynb
│
├── tests/
│   ├── test_api.py
│   └── test_cases.json
│
├── docs/
│   ├── Slide Deck.ppt
│   └── Results Inference.docx
|
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

## Setup Instructions

### Clone the repository

```bash
git clone <repo-url>
cd Python-StackOverflow-QA-Assistant
```

### Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Add environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```


### Run the API

Start the FastAPI app with either of the following:

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

### Open API docs

```text
http://127.0.0.1:8000/docs
```

## Data Files

Due to GitHub file size limits, the dataset and FAISS index are not included.

Required files:

- filtered_python_data.csv
- models/faiss_sample_index/index.faiss
- models/faiss_sample_index/index.pkl

Download:

https://drive.google.com/drive/folders/1a8OCB1BJTrvPjtUAtmlntPKEsyZ1KhsQ?usp=sharing

Place them in:

data/
models/faiss_sample_index/

## Architecture

### A. Dataset Preparation

A Stack Overflow dataset is cleaned and transformed into a structured CSV containing Python-related Q&A records.

### B. RAG Pipeline + API

The cleaned dataset is converted into LangChain documents, chunked, embedded, stored in FAISS, and used for retrieval-based question answering via FastAPI.

```text
Stack Overflow Dataset
        ↓
Dataset_Preparation.ipynb
        ↓
Cleaned / Filtered CSV
        ↓
LLM_RAG_Pipeline.ipynb
        ↓
LangChain Documents
        ↓
Chunking
        ↓
SentenceTransformer Embeddings
        ↓
FAISS Vector Store
        ↓
Retriever (Similarity)
        ↓
GPT-4o-mini
        ↓
Grounded Answer + Sources
        ↓
FastAPI
        ↓
API Testing
```