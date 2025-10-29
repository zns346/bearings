# services/embeddings.py
import openai
import numpy as np

openai.api_key = os.environ.get("OPENAI_API_KEY")

def get_embedding(text):
    resp = openai.Embedding.create(
        input=text,
        model="text-embedding-3-small"
    )
    return resp['data'][0]['embedding']
