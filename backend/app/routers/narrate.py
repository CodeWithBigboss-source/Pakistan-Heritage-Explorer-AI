from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

from app.tts import synthesize_speech, AUDIO_DIR

router = APIRouter(prefix="/api", tags=["narration"])


class NarrateRequest(BaseModel):
    text: str


class NarrateResponse(BaseModel):
    audio_url: str


@router.post("/narrate", response_model=NarrateResponse)
async def narrate(req: NarrateRequest):
    try:
        filename = await synthesize_speech(req.text)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return NarrateResponse(audio_url=f"/api/audio/{filename}")


@router.get("/audio/{filename}")
def get_audio(filename: str):
    filepath = os.path.join(AUDIO_DIR, filename)
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Audio file not found")
    return FileResponse(filepath, media_type="audio/mpeg")