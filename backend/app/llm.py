"""
llm.py
------
Wraps calls to the local Ollama LLM server.

Two functions:
  - generate_explanation(place_name, history) -> AI Guide narration text
  - generate_answer(question, context) -> Ask AI response, grounded in RAG context

Ollama runs as a local background service at http://localhost:11434
(started automatically once installed - see Phase 0). The `ollama` Python
package talks to that service over HTTP under the hood.
"""

import ollama

MODEL_NAME = "llama3.2:3b"


def generate_explanation(place_name: str, history: str) -> str:
    prompt = (
        f"Act as an engaging tour guide. Using ONLY the facts below, "
        f"explain {place_name} in 2 short, exciting paragraphs (about 80-100 "
        f"words total) for a visitor. Do not invent facts.\n\n"
        f"Facts:\n{history}\n\n"
        f"Engaging explanation:"
    )

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={
            "num_predict": 220,   # hard cap on output tokens - prevents rambling
            "temperature": 0.7,
        },
    )
    return response["message"]["content"].strip()


def generate_answer(question: str, context: str, place_name: str) -> str:
    if not context:
        return (
            f"I don't have enough information about {place_name} to answer "
            f"that confidently. Try asking about its history, location, or "
            f"interesting facts."
        )

    prompt = (
        f"You are a knowledgeable guide for {place_name}, a historical site in Pakistan. "
        f"Answer using ONLY the context below, in 2-3 sentences. "
        f"If the context lacks the answer, say so rather than guessing.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        f"Answer:"
    )

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={
            "num_predict": 120,
            "temperature": 0.5,
        },
    )
    return response["message"]["content"].strip()