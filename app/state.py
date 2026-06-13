from typing import TypedDict

class GraphState(TypedDict):
    question: str
    query: str
    documents: list
    answer: str
    relevant: bool
    retry_count: int