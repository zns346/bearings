from fastapi import APIRouter
from ...faiss_system import search

router = APIRouter(prefix="/search")

@router.get("/")
def search_bearings(query: str, k: int = 5):
    results = search(query, k)
    return results
