"""
routers/places.py
------------------
All place-related API routes:
  GET  /api/places          -> list of all places (for home page cards)
  GET  /api/places/{slug}   -> single place detail (for place page)
  POST /api/explain         -> AI Tour Guide narration
  POST /api/ask             -> Ask AI (RAG-grounded Q&A)
"""

import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import HistoricalPlace
from app.schemas import (
    PlaceCard, PlaceDetail, ExplainRequest, ExplainResponse,
    AskRequest, AskResponse,
)
from app.llm import generate_explanation, generate_answer
from app.rag import retrieve_context

router = APIRouter(prefix="/api", tags=["places"])


def _row_to_card(place: HistoricalPlace) -> PlaceCard:
    return PlaceCard(
        id=place.id,
        name=place.name,
        slug=place.slug,
        city=place.city,
        description=place.description,
        image_urls=json.loads(place.image_urls),
    )


def _row_to_detail(place: HistoricalPlace) -> PlaceDetail:
    return PlaceDetail(
        id=place.id,
        name=place.name,
        slug=place.slug,
        city=place.city,
        province=place.province,
        description=place.description,
        history=place.history,
        year_built=place.year_built,
        latitude=place.latitude,
        longitude=place.longitude,
        image_urls=json.loads(place.image_urls),
        video_id=place.video_id,
        interesting_facts=json.loads(place.interesting_facts),
    )


@router.get("/places", response_model=list[PlaceCard])
def list_places(db: Session = Depends(get_db)):
    places = db.query(HistoricalPlace).all()
    return [_row_to_card(p) for p in places]


@router.get("/places/{slug}", response_model=PlaceDetail)
def get_place(slug: str, db: Session = Depends(get_db)):
    place = db.query(HistoricalPlace).filter(HistoricalPlace.slug == slug).first()
    if not place:
        raise HTTPException(status_code=404, detail=f"Place '{slug}' not found")
    return _row_to_detail(place)


@router.post("/explain", response_model=ExplainResponse)
def explain_place(req: ExplainRequest, db: Session = Depends(get_db)):
    """
    req.place is expected to be a slug (e.g. "mohenjo-daro").
    We fetch the place's real history text and pass it to the LLM as
    grounding, so the narration stays factually anchored.
    """
    place = db.query(HistoricalPlace).filter(HistoricalPlace.slug == req.place).first()
    if not place:
        raise HTTPException(status_code=404, detail=f"Place '{req.place}' not found")

    explanation = generate_explanation(place.name, place.history)
    return ExplainResponse(explanation=explanation)


@router.post("/ask", response_model=AskResponse)
def ask_ai(req: AskRequest, db: Session = Depends(get_db)):
    place = db.query(HistoricalPlace).filter(HistoricalPlace.slug == req.place).first()
    if not place:
        raise HTTPException(status_code=404, detail=f"Place '{req.place}' not found")

    context = retrieve_context(req.question, req.place, top_k=2)
    answer = generate_answer(req.question, context, place.name)
    return AskResponse(answer=answer)