from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app import models
# from app.routers import places  # NEW
from app.routers import places, narrate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pakistan Heritage Explorer AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(places.router)
app.include_router(narrate.router) 

@app.get("/")
def root():
    return {"status": "ok", "message": "Pakistan Heritage Explorer AI API is running"}