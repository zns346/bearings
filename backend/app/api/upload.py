from fastapi import APIRouter, UploadFile, File
import pandas as pd
import os

router = APIRouter(prefix="/upload")

@router.post("/")
async def upload_excel(file: UploadFile = File(...)):
    contents = await file.read()
    path = "backend/data/bearings.xlsx"
    with open(path, "wb") as f:
        f.write(contents)
    return {"status": "uploaded", "file": path}
