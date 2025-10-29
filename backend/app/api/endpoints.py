from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..db.base import SessionLocal
from ..services.generator import generate_and_store, qdrant
from ..core.config import settings

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class BearingIn(BaseModel):
    bearing_type: str
    code: str | None = None
    seals: str | None = None
    clearance: str | None = None
    other_suffix: str | None = None
    make: str | None = None

class GenerateOut(BaseModel):
    id: int
    sap_name: str
    full_description: str
    qdrant_id: str | None = None

@router.post("/generate", response_model=GenerateOut)
def generate(bearing: BearingIn, db: Session = Depends(get_db)):
    try:
        rec = generate_and_store(db, bearing.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {
        "id": rec.id,
        "sap_name": rec.sap_name,
        "full_description": rec.full_description,
        "qdrant_id": rec.qdrant_id
    }

class SearchIn(BaseModel):
    query: str
    top_k: int = 5

@router.post("/search")
def search_similar(payload: SearchIn):
    # create embedding, then query Qdrant for nearest
    from ..services.generator import embed_text
    vec = embed_text(payload.query)
    hits = qdrant.search(
        collection_name=settings.qdrant_collection, query_vector=vec, limit=payload.top_k
    )
    results = []
    for h in hits:
        results.append({
            "id": h.id,
            "score": h.score,
            "payload": h.payload
        })
    return {"results": results}
