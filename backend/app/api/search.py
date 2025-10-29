from fastapi import APIRouter, Query
from app.services.embeddings import EmbeddingGenerator
from app.services.vector_store import FaissVectorStore

router = APIRouter()
embedder = EmbeddingGenerator()
store = FaissVectorStore()

@router.get("/search")
async def search_bearings(q: str = Query(..., description="Search query")):
    q_vector = embedder.generate(q)
    results = store.search(q_vector)
    return {"query": q, "results": results}
