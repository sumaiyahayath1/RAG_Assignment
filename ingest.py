from app.ingestion.loader import load_document
from app.ingestion.splitter import split_docs
from app.ingestion.vectorstore import db

docs = []

for file in [
    "docs/fastapi.md",
    "docs/pydantic.md",
    "docs/langchain.md"
]:
    docs.extend(load_document(file))

chunks = split_docs(docs)

db.add_documents(chunks)

print("Documents indexed successfully!")