from fastapi import APIRouter

router = APIRouter()

@router.get("/documents")
def documents():
    return {"documents": ["fastapi.md", "langchain.md", "pydantic.md"]}