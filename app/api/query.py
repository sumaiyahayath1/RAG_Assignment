from fastapi import APIRouter
from pydantic import BaseModel
from app.ingestion.vectorstore import db

router = APIRouter()

class QueryRequest(BaseModel):
    question: str

@router.post("/query")
def query(request: QueryRequest):

    docs = db.similarity_search(request.question, k=1)

    answer = docs[0].page_content if docs else "No relevant information found."

    return {
        "question": request.question,
        "answer": answer
    }