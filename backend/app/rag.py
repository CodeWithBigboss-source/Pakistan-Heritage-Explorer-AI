"""
rag.py
------
Lightweight RAG (Retrieval-Augmented Generation) module.

Responsibilities:
1. ingest_places() - reads all places from SQLite, embeds their text content,
   and stores embeddings in ChromaDB (run once, or whenever data changes).
2. retrieve_context() - given a question + a place slug, finds the most
   relevant chunk(s) of that place's text to feed to the LLM as context.

We embed using HuggingFace's all-MiniLM-L6-v2 - same model used in
AstroBot-RAG. It's small (~80MB), fast on CPU, and good enough for this
scale of data (10 places, a few paragraphs each).
"""

import json
import chromadb
from sentence_transformers import SentenceTransformer
from app.database import SessionLocal
from app.models import HistoricalPlace

CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "heritage_places"

_embedder = None
_chroma_client = None
_collection = None


def get_embedder():
    """Lazy-load the embedding model once, reuse across calls."""
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")
    return _embedder


def get_collection():
    """Lazy-load the ChromaDB client + collection once, reuse across calls."""
    global _chroma_client, _collection
    if _collection is None:
        _chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        _collection = _chroma_client.get_or_create_collection(name=COLLECTION_NAME)
    return _collection


def build_place_chunks(place: HistoricalPlace):
    """
    Splits one place's data into a few text "chunks" for embedding.
    We keep chunks small and focused so retrieval is precise:
      - one chunk for the description + history
      - one chunk for interesting facts
    This mirrors the chunking approach used in PakBot/AstroBot-RAG.
    """
    facts = json.loads(place.interesting_facts)
    facts_text = " ".join(facts)

    chunks = [
        {
            "id": f"{place.slug}-history",
            "text": f"{place.name}: {place.description} {place.history}",
            "metadata": {"slug": place.slug, "section": "history"},
        },
        {
            "id": f"{place.slug}-facts",
            "text": f"{place.name} interesting facts: {facts_text}",
            "metadata": {"slug": place.slug, "section": "facts"},
        },
    ]
    return chunks


def ingest_places():
    """
    Reads all places from SQLite, builds chunks, embeds them, and
    upserts into ChromaDB. Safe to re-run - upsert overwrites by ID.
    """
    db = SessionLocal()
    try:
        places = db.query(HistoricalPlace).all()
        if not places:
            print("No places found in DB. Run seed_data.py first.")
            return

        embedder = get_embedder()
        collection = get_collection()

        all_ids, all_texts, all_metadatas = [], [], []
        for place in places:
            for chunk in build_place_chunks(place):
                all_ids.append(chunk["id"])
                all_texts.append(chunk["text"])
                all_metadatas.append(chunk["metadata"])

        print(f"Embedding {len(all_texts)} chunks...")
        embeddings = embedder.encode(all_texts, show_progress_bar=True).tolist()

        collection.upsert(
            ids=all_ids,
            embeddings=embeddings,
            documents=all_texts,
            metadatas=all_metadatas,
        )
        print(f"Ingested {len(all_texts)} chunks into ChromaDB at {CHROMA_PATH}")
    finally:
        db.close()


def retrieve_context(question: str, slug: str, top_k: int = 2) -> str:
    """
    Given a user question and a place slug, returns the most relevant
    text chunk(s) for that place to use as LLM context.

    We filter by slug using ChromaDB's `where` clause so we only ever
    retrieve context from the place the user is currently asking about -
    this prevents cross-contamination (e.g. answering a Taxila question
    with Lahore Fort facts).
    """
    embedder = get_embedder()
    collection = get_collection()

    query_embedding = embedder.encode([question]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k,
        where={"slug": slug},
    )

    documents = results.get("documents", [[]])[0]
    if not documents:
        return ""
    return "\n\n".join(documents)


if __name__ == "__main__":
    ingest_places()