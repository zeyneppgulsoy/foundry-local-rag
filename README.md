# Foundry Local RAG

A fully offline, local RAG (Retrieval-Augmented Generation) assistant powered by Microsoft Foundry Local. It chunks documents into embeddings, stores them in SQLite, retrieves the most relevant chunks for a given question, and generates answers using a local language model (phi-3.5-mini) grounded strictly in that context.

## Features
- Runs completely offline (except for the initial model download)
- Document chunking and embedding generation
- Retrieval via cosine similarity
- Local storage with SQLite
- Refuses to answer out-of-scope questions instead of hallucinating

## Setup
1. Install Python 3.11+ and create a virtual environment
2. Install Foundry Local: `winget install Microsoft.FoundryLocal`
3. Install dependencies: `pip install foundry-local-sdk-winml openai numpy`

## Usage
1. `python database_setup.py` — creates the database
2. `python ingest.py` — processes documents and writes them to the database
3. `python app.py` — starts the interactive chat

## Project Structure
- `documents/` — source documents
- `chunking.py` — document chunking
- `database_setup.py` — database schema
- `ingest.py` — embedding generation and storage
- `retrieval.py` — finds the most relevant chunks
- `generate.py` — generates answers using the LLM
- `app.py` — CLI interface