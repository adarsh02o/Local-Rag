# Local RAG

A 100% local, free Retrieval-Augmented Generation (RAG) system using LangChain, Hugging Face local models (`BAAI/bge-m3`), and Qdrant Vector Search. 

## Features
- **Local Embeddings:** Uses the `BAAI/bge-m3` embedding model via `sentence-transformers` locally on your machine (no API key required).
- **Vector Database:** Uses Qdrant running locally via Docker to store and query generated vector embeddings.
- **Python Pipeline:** Simple scripts to ingest a PDF into chunks and retrieve information via similarity search.

## Setup

1. **Start the Vector Database:**
   Ensure Docker is installed, then spin up the Qdrant container:
   ```bash
   docker-compose up -d
   ```

2. **Activate Environment and Install Dependencies:**
   Make sure your virtual environment is activated and install requirements:
   ```bash
   pip install -r requirment.txt
   ```
   *(Note: ensure `sentence-transformers`, `langchain-huggingface`, `langchain-qdrant`, `pypdf`, and `qdrant-client` are installed)*

## Usage

### 1. Ingest Data (`main.py`)
Reads the `javascript_tutorial.pdf` from the `data/` folder, chunks the text, locally embeds it using `bge-m3`, and stores it into the Qdrant vector database.
```bash
python main.py
```

### 2. Retrieval Search (`retrieval.py`)
Queries the vector database using the exact same local model to find the most mathematically similar text chunks to your question.
```bash
python retrieval.py
```