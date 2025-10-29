from fastapi import APIRouter, UploadFile
import pandas as pd
from app.services.embeddings import EmbeddingGenerator
from app.services.vector_store import FaissVectorStore

router = APIRouter()
embedder = EmbeddingGenerator()
store = FaissVectorStore()

@router.post("/upload")
async def upload_excel(file: UploadFile):
    df = pd.read_excel(file.file)
    vectors, metas = [], []

    for _, row in df.iterrows():
        # Create a semantic text description
        text = f"{row['Bearing Type']} {row['Bearing Sub-Type']} {row['Bearing Number']} {row['Seals/Shields']} {row.get('Application', '')}"
        vector = embedder.generate(text)
        meta = row.to_dict()
        vectors.append(vector)
        metas.append(meta)

    store.add(vectors, metas)
    return {"status": "success", "records_added": len(metas)}
