from fastapi import FastAPI
from app.api import upload, search

app = FastAPI(title="Bearing Vector Search API")

app.include_router(upload.router, prefix="/api")
app.include_router(search.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Bearing VectorDB API running locally!"}
