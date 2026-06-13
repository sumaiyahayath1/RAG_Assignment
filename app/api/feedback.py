from fastapi import APIRouter

router = APIRouter()

@router.post("/feedback")
def feedback():
    return {"status": "saved"}