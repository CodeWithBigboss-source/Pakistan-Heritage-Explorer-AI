# 🏛️ Pakistan Heritage Explorer AI

An interactive AI-powered digital museum that lets users explore Pakistan's top 10 historical sites through rich imagery, embedded videos, AI-generated narration, and a grounded conversational AI guide — built as a full-stack portfolio project demonstrating RAG, local LLM inference, and modern React engineering.

🔗 **Live walkthrough:** *(add a demo video/GIF link here once recorded)*

---

## ✨ Features

- **10 curated historical sites** — Mohenjo-Daro, Taxila, Lahore Fort, Badshahi Mosque, Rohtas Fort, Harappa, Katas Raj Temples, Minar-e-Pakistan, Kartarpur Gurdwara, and Shalimar Gardens
- **AI Tour Guide** — an LLM rewrites each site's factual history into an engaging, spoken-style narration, grounded strictly in the underlying dataset to avoid hallucination
- **Ask AI (RAG)** — ask free-form questions about any site; answers are retrieved via semantic search over a vector store and grounded in the actual place data, not the model's general training knowledge
- **AI Narration (TTS)** — one-click text-to-speech playback of the AI guide's explanation using Microsoft Edge-TTS
- **Embedded video & map** — YouTube documentary embeds and an interactive map per site
- **Modern, museum-style UI** — Heritage Luxury color theme, Cinzel/Inter typography, Framer Motion animations, fully responsive

---

## 🧠 Architecture & AI Design

This project intentionally swaps a few choices from a "textbook" production stack for **free, local-first alternatives** that still demonstrate the same engineering patterns:

| Concern | Typically | Used here | Why |
|---|---|---|---|
| Database | PostgreSQL | SQLite | Zero-setup, file-based, fully sufficient at this scale; swappable via one config line |
| LLM | OpenAI API | Local LLM via [Ollama](https://ollama.com) (`llama3.2:3b`) | No API cost, runs fully offline, demonstrates local inference constraints/tradeoffs |
| Embeddings | OpenAI Embeddings | HuggingFace `all-MiniLM-L6-v2` | Free, fast, well-suited to small-scale semantic search |
| Vector store | — | ChromaDB | Lightweight, persistent, simple to reason about |
| TTS | — | Edge-TTS | Free, no API key, natural-sounding |

**RAG pipeline:** each historical site's text is chunked (history+description, and facts, as separate chunks), embedded with `all-MiniLM-L6-v2`, and stored in ChromaDB with a `slug` metadata filter. When a user asks a question, the query is embedded and matched only against that site's chunks — preventing cross-site contamination (e.g. a Taxila question never retrieves Lahore Fort context).

**Two distinct LLM roles:**
- *AI Guide* = narrator. Takes already-known facts and re-tells them in an engaging tone.
- *Ask AI* = retriever-grounded answerer. Takes an arbitrary user question, retrieves relevant context via RAG, and synthesizes a direct answer — true retrieval-augmented generation.

---

## 🛠️ Tech Stack

**Frontend:** React, Vite, Tailwind CSS, React Router, Axios, Framer Motion, React Icons
**Backend:** FastAPI, SQLAlchemy, Pydantic, Uvicorn
**Database:** SQLite
**AI/ML:** Ollama (local LLM), HuggingFace Sentence Transformers, ChromaDB, Edge-TTS

---

## 📁 Project Structure
pakistan-heritage-explorer/

├── backend/

│   ├── app/

│   │   ├── main.py          # FastAPI entrypoint

│   │   ├── database.py      # SQLite connection setup

│   │   ├── models.py        # SQLAlchemy ORM models

│   │   ├── schemas.py       # Pydantic request/response schemas

│   │   ├── llm.py           # Ollama LLM wrapper (AI Guide + Ask AI)

│   │   ├── rag.py           # ChromaDB + embedding pipeline

│   │   ├── tts.py           # Edge-TTS narration generation

│   │   └── routers/

│   │       ├── places.py    # /api/places, /api/explain, /api/ask

│   │       └── narrate.py   # /api/narrate, /api/audio

│   ├── seed_data.py         # One-time DB seeding script

│   ├── download_images.py   # Wikimedia image downloader

│   └── requirements.txt

└── frontend/

├── src/

│   ├── pages/

│   │   ├── HomePage.jsx

│   │   └── PlacePage.jsx

│   ├── components/

│   │   ├── Navbar.jsx

│   │   ├── PlaceCard.jsx

│   │   └── LoadingDots.jsx

│   └── api/client.js

└── public/assets/images/

---

## 🚀 Running Locally

### Prerequisites
- Python 3.11+
- Node.js 18+
- [Ollama](https://ollama.com) installed, with a model pulled: `ollama pull llama3.2:3b`

### Backend
```bash
cd backend
python -m venv venv
.\venv\Scripts\Activate      # Windows
pip install -r requirements.txt
python seed_data.py          # seed the database
python -m app.rag            # build the vector store
uvicorn app.main:app --reload
```
Backend runs at `http://localhost:8000` (API docs at `/docs`).

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at `http://localhost:5173`.

---

## ⚠️ Known Limitations

- LLM inference runs on CPU with no GPU acceleration, so AI Guide and Ask AI responses can take anywhere from several seconds to over a minute depending on hardware — this is an explicit local-first/no-API-cost tradeoff, not a bug.
- Built and tested for desktop-first use, with a mobile-responsive pass; not yet tested across all device sizes.

---

## 👤 Author

**Malik Ahsan Nasar**
[GitHub: CodeWithBigboss-source](https://github.com/CodeWithBigboss-source)