from typing import List

from django.conf import settings

import chromadb
from chromadb.config import Settings as ChromaSettings
from sentence_transformers import SentenceTransformer

# Initialize sentence-transformers model once
_EMBED_MODEL = SentenceTransformer("all-MiniLM-L6-v2")

# Initialize chroma client pointing to the chroma server started via docker-compose
_chroma_client = chromadb.Client(
    ChromaSettings(
        chroma_api_impl="chromadb.api.fastapi.FastAPI",
        chroma_server_host=getattr(settings, "CHROMA_HOST", "127.0.0.1"),
        chroma_server_http_port=int(getattr(settings, "CHROMA_PORT", 8000)),
    )
)

COLLECTION_NAME = "diaries"


def get_embedding(text: str) -> List[float]:
    emb = _EMBED_MODEL.encode(text)
    return [float(x) for x in emb.tolist()]


def upsert_diary_vector(diary_id: int, text: str, metadata: dict):
    collection = _chroma_client.get_or_create_collection(name=COLLECTION_NAME)
    emb = get_embedding(text)
    collection.add(
        ids=[str(diary_id)],
        metadatas=[metadata],
        documents=[text],
        embeddings=[emb],
    )


def query_similar(text: str, top_k: int = 5):
    collection = _chroma_client.get_or_create_collection(name=COLLECTION_NAME)
    emb = get_embedding(text)
    results = collection.query(query_embeddings=[emb], n_results=top_k, include=["documents", "metadatas"])
    items = []
    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    ids = results.get("ids", [[]])[0] if results.get("ids") is not None else [None] * len(docs)
    for doc, meta, id_ in zip(docs, metas, ids):
        items.append({"id": id_, "text": doc, "metadata": meta})
    return items
