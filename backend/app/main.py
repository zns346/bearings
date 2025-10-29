from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import os

from services.vector_store import VectorStore

DATA_FILE = "backend/data/bearings.xlsx"
REQUIRED_COLUMNS = [
    "Bearing Type",
    "Subtype / Series",
    "Bearing Number / Code",
    "Seals / Shields",
    "Other Suffixes",
    "Make / Application",
    "d (mm)",
    "D (mm)",
    "B (mm)",
    "Weight (g)",
    "Material",
    "Dynamic Load Rating (Cr)",
    "Static Load Rating (Cor)",
    "Origin / Manufacturer Code",
    "ISO Reference / Standard",
    "Remarks / Notes",
]

app = FastAPI(title="Bearing Data Platform")
store = VectorStore()

class BearingInput(BaseModel):
    bearing_type: str
    series: str
    suffixes: str = ""
    manufacturer: str = ""
    category: str = "Main"

@app.get("/")
def root():
    return {"message": "Bearing Data Platform is running"}

@app.post("/generate")
def generate_bearing(data: BearingInput):
    short_name = f"{data.bearing_type.upper()} {data.series} {data.suffixes}".strip()
    full_name = f"{data.bearing_type.upper()} {data.series} {data.suffixes} {data.manufacturer}".strip()
    if len(short_name) > 40:
        short_name = short_name[:40]
    return {"short_name": short_name, "full_name": full_name}

@app.post("/add")
def add_bearing(data: BearingInput):
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=REQUIRED_COLUMNS)
    else:
        df = pd.read_excel(DATA_FILE)

    combined = f"{data.bearing_type.upper()}|{data.series}|{data.suffixes}"
    if any((df["Bearing Type"].str.upper() == data.bearing_type.upper()) &
           (df["Subtype / Series"] == data.series) &
           (df["Other Suffixes"] == data.suffixes)):
        raise HTTPException(status_code=400, detail="Duplicate bearing exists")

    new_row = {
        "Bearing Type": data.bearing_type.upper(),
        "Subtype / Series": data.series,
        "Other Suffixes": data.suffixes,
        "Make / Application": data.manufacturer,
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(DATA_FILE, index=False)
    store.add_vectors([combined])
    return {"status": "success", "message": "Bearing added"}

@app.get("/search")
def search_bearing(query: str, k: int = 5):
    distances, indices = store.search(query, k)
    if not os.path.exists(DATA_FILE):
        return []
    df = pd.read_excel(DATA_FILE)
    results = []
    for idx, dist in zip(indices[0], distances[0]):
        item = df.iloc[idx].to_dict()
        item["similarity"] = float(dist)
        results.append(item)
    return results
