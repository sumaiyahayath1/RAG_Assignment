from langchain_community.vectorstores import Chroma
from app.ingestion.embeddings import embedding_model

db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embedding_model
)