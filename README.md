# Personal RAG: README Chunker & Query Assistant

This project is a Retrieval-Augmented Generation (RAG) pipeline designed specifically for **chunking and querying Markdown README files**. 

Unlike generic text splitters that cut text off at arbitrary character limits, this application uses a specialized Markdown header splitter to preserve the structural context of the document. It knows when a new section begins (like "Installation" or "API Reference"), ensuring that the language model understands the exact context of the retrieved chunks.

## Features

- **Smart Markdown Chunking:** Utilizes Langchain's `MarkdownHeaderTextSplitter` to split text logically based on Markdown headers (`#`, `##`, `###`).
- **Recursive Sub-chunking:** Automatically sub-chunks sections that are too large while retaining their header metadata.
- **100% Local Privacy:** 
  - **Embeddings:** Uses HuggingFace's `all-MiniLM-L6-v2` to generate vector embeddings locally.
  - **Vector Database:** Uses ChromaDB to persist the chunked vectors to a local `db/` folder.
  - **LLM Inference:** Integrates with Ollama running the `phi3` model to generate answers.

## Prerequisites

- Python 3.10+
- Ollama installed and running locally.

## Setup

1. **Create and Activate a Virtual Environment:**
   Run the following commands in your terminal to isolate your project dependencies:
   ```bash
   # Create the virtual environment
   python -m venv .venv

   # Activate it (Windows)
   .venv\Scripts\activate

   # Activate it (macOS/Linux)
   source .venv/bin/activate
   ```

2. **Install Dependencies:**
   Ensure you have a `requirements.txt` file in your root directory, then install the necessary packages:
   ```bash
   pip install -r requirements.txt
   ```

3. **Pull the Ollama Model:**
   Make sure Ollama is running and pull the `phi3` model:
   ```bash
   ollama pull phi3
   ```

4. **Prepare Data Directory:**
   Create a `data/` directory in the root of the project to store your Markdown files.

## Usage

### 1. Ingestion (Chunking the README)

Place the Markdown file you want to query inside the `data/` directory and name it `README.md` (`data/README.md`).

Run the ingestion script:
```bash
python ingest.py
```
This reads the markdown file, chunks it intelligently by its headers, generates embeddings, and saves the resulting index locally to the `db/` directory.

### 2. Querying

Once the database is populated, run the query script to ask questions about your README:
```bash
python query.py
```

You will be prompted to enter a question. The script will retrieve the top 3 most relevant chunks from your local ChromaDB and use the `phi3` model to formulate an answer.

## Future Roadmap: GitHub Integration

Integrating this pipeline directly into your GitHub workflow will allow for automated documentation management across entire repositories.

### GitHub Account Synchronization

* **Automated Repository Scanning:** Implement a workflow to scan all public and private repositories for a specific GitHub account.
* **README Extraction:** Identify and extract `README.md` files from the root of every project.
* **Centralized Vector Store:** Maintain a unified ChromaDB instance that stores the structural context of all your projects in one place.

### LLM Context Engine

* **Global Context Retrieval:** Allow LLMs to query the centralized database to understand your entire portfolio's architecture, installation steps, and API patterns.
* **Webhook Integration:** Use GitHub Webhooks to trigger the `ingest.py` script automatically whenever a README is updated, ensuring the vector database is always current.
* **Contextual Bot:** Deploy a bot capable of answering cross-repo questions, such as "Which of my projects use the phi3 model?" or "What are the common prerequisites across my RAG tools?"
