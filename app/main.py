from fastapi import FastAPI

from app.api.query import router as query_router
from app.api.documents import router as documents_router
from app.api.feedback import router as feedback_router
from app.api.ingest import router as ingest_router

app = FastAPI(title="RAG Technical Assistant")

app.include_router(query_router)
app.include_router(documents_router)
app.include_router(feedback_router)
app.include_router(ingest_router)

@app.get("/")
def root():
    return {"message": "RAG Assistant Running"}