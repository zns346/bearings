import re
import uuid
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, PointStruct
from ..core.config import settings

# Init OpenAI client
client = OpenAI(api_key=settings.openai_api_key)

# Qdrant client
qdrant = QdrantClient(url=settings.qdrant_url)

# Ensure collection exists
def ensure_collection():
    try:
        qdrant.get_collection(collection_name=settings.qdrant_collection)
    except Exception:
        qdrant.recreate_collection(
            collection_name=settings.qdrant_collection,
            vectors_config=VectorParams(size=1536, distance="Cosine")  # size will be set by embedding model; using high default
        )

ensure_collection()

def _normalize_text(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip()).upper()

def build_full_description(data: dict) -> str:
    parts = []
    if data.get("code"):
        parts.append(data["code"])
    parts.append(data.get("bearing_type", ""))
    if data.get("seals"):
        parts.append(data["seals"])
    if data.get("clearance"):
        parts.append(data["clearance"])
    if data.get("other_suffix"):
        parts.append(data["other_suffix"])
    if data.get("make"):
        parts.append(f"({data['make']})")
    return " ".join([p for p in parts if p]).strip()

def build_sap_name(data: dict, max_len: int = 40) -> str:
    # Build core: "<TYPE> <CODE> <SUFFIXES...>" and ensure <= max_len
    t = _normalize_text(data.get("bearing_type", ""))
    code = (data.get("code") or "").strip()
    seals = (data.get("seals") or "").strip()
    clearance = (data.get("clearance") or "").strip()
    other = (data.get("other_suffix") or "").strip()

    # Core candidate order of importance: type + code + seals + clearance + other
    segments = [t]
    if code:
        segments.append(code)
    # helper to try combinations while ensuring char limit
    def render(segs):
        s = " ".join([seg for seg in segs if seg])
        return re.sub(r"\s+", " ", s).strip().upper()
    # Try to include decreasingly important items
    candidates = [
        segments + [seals, clearance, other],
        segments + [seals, clearance],
        segments + [seals],
        segments + [clearance],
        segments + [other],
        segments,
    ]
    for cand in candidates:
        s = render(cand)
        if len(s) <= max_len:
            return s
    # If still too long, truncate type while preserving code at end
    type_text = t
    if code:
        # leave code and try truncating type
        remaining = max_len - (1 + len(code))
        short_type = (type_text[:remaining]).rstrip()
        return f"{short_type} {code}".strip()[:max_len].upper()
    # as last resort, force uppercase truncation
    return (render([t])[:max_len]).upper()

def embed_text(text: str):
    # OpenAI embeddings
    if not text:
        text = ""
    resp = client.embeddings.create(input=text, model=settings.embed_model)
    return resp.data[0].embedding

def insert_to_qdrant(payload: dict, vector: list):
    point_id = str(uuid.uuid4())
    point = PointStruct(id=point_id, vector=vector, payload=payload)
    qdrant.upsert(collection_name=settings.qdrant_collection, points=[point])
    return point_id

def generate_and_store(db_session, input_data: dict):
    # input_data expected keys: bearing_type, code, seals, clearance, other_suffix, make
    # normalize
    input_data["bearing_type"] = _normalize_text(input_data.get("bearing_type", ""))
    input_data["seals"] = _normalize_text(input_data.get("seals", "")) or None
    input_data["clearance"] = _normalize_text(input_data.get("clearance", "")) or None
    input_data["other_suffix"] = _normalize_text(input_data.get("other_suffix", "")) or None
    input_data["make"] = input_data.get("make")

    full_desc = build_full_description(input_data)
    sap = build_sap_name(input_data, max_len=40)

    # create DB record
    from ..db.crud import create_bearing
    bearing_rec = create_bearing(db_session, {
        "code": input_data.get("code"),
        "bearing_type": input_data["bearing_type"],
        "seals": input_data.get("seals"),
        "clearance": input_data.get("clearance"),
        "other_suffix": input_data.get("other_suffix"),
        "sap_name": sap,
        "full_description": full_desc,
    })

    # embeddings & vector insert
    text_for_embedding = full_desc or sap
    vector = embed_text(text_for_embedding)
    payload = {
        "db_id": bearing_rec.id,
        "sap_name": sap,
        "full_description": full_desc,
        "code": input_data.get("code"),
        "bearing_type": input_data["bearing_type"]
    }
    qdrant_id = insert_to_qdrant(payload, vector)

    # update record to store qdrant id
    bearing_rec.qdrant_id = qdrant_id
    db_session.add(bearing_rec)
    db_session.commit()
    db_session.refresh(bearing_rec)

    return bearing_rec
