# RAG Technical Assistant

A Retrieval-Augmented Generation (RAG) application built using FastAPI, LangChain, HuggingFace Embeddings, and ChromaDB.

## Features

* Document ingestion
* Text chunking
* Vector embeddings
* ChromaDB vector storage
* Semantic document retrieval
* FastAPI REST API

## Run

Install dependencies:

pip install -r requirements.txt

Index documents:

python ingest.py

Start API:

uvicorn app.main:app --reload

Open:

http://127.0.0.1:8000/docs
