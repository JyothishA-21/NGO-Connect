import os
from typing import Dict, Optional

import requests

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
OPENAI_MODEL_CLASSIFY = os.getenv("OPENAI_MODEL_CLASSIFY", "gpt-3.5-turbo")
OPENAI_MODEL_GENERATE = os.getenv("OPENAI_MODEL_GENERATE", OPENAI_MODEL_CLASSIFY)
OPENAI_MODEL_EMBED = os.getenv("OPENAI_MODEL_EMBED", "text-embedding-3-small")


class NLPClientError(Exception):
    pass


def _require_api_key() -> None:
    if not OPENAI_API_KEY:
        raise NLPClientError("OPENAI_API_KEY is not set in environment variables")


def classify_message(content: str) -> Dict[str, Optional[float]]:
    """Classify a message into category and sentiment using OpenAI Chat API.

    Returns a dict with keys: category (str), sentiment (str), confidence (float).
    """
    _require_api_key()
    url = f"{OPENAI_API_BASE}/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    system_msg = (
        "You are an assistant that classifies NGO platform messages. "
        "Given a message, return a short JSON object with keys: "
        "category (one of: donation_query, volunteering, complaint, feedback, other), "
        "sentiment (one of: positive, neutral, negative), and confidence (0-1)."
    )
    user_msg = f"Message: {content}".strip()
    payload = {
        "model": OPENAI_MODEL_CLASSIFY,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        "temperature": 0.0,
    }
    resp = requests.post(url, json=payload, headers=headers, timeout=20)
    if resp.status_code != 200:
        raise NLPClientError(f"OpenAI classify error: {resp.status_code} {resp.text[:200]}")
    data = resp.json()
    try:
        content = data["choices"][0]["message"]["content"]
    except Exception as exc:  # noqa: BLE001
        raise NLPClientError(f"Unexpected OpenAI classify response: {data}") from exc

    import json as _json

    try:
        parsed = _json.loads(content)
    except Exception as exc:  # noqa: BLE001
        raise NLPClientError(f"Failed to parse OpenAI JSON: {content}") from exc

    category = str(parsed.get("category", "other")).strip().lower() or "other"
    sentiment = str(parsed.get("sentiment", "neutral")).strip().lower() or "neutral"
    try:
        confidence = float(parsed.get("confidence", 0.7))
    except Exception:
        confidence = 0.7

    return {
        "category": category,
        "sentiment": sentiment,
        "confidence": confidence,
    }


def embed_text(text: str) -> Optional[list]:
    """Get an embedding vector for text using OpenAI embeddings API.

    This will be useful later for volunteer–NGO matching and semantic search.
    Returns a list of floats or None on failure.
    """
    _require_api_key()
    url = f"{OPENAI_API_BASE}/embeddings"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {"model": OPENAI_MODEL_EMBED, "input": text}
    resp = requests.post(url, json=payload, headers=headers, timeout=20)
    if resp.status_code != 200:
        raise NLPClientError(f"OpenAI embed error: {resp.status_code} {resp.text[:200]}")
    data = resp.json()
    try:
        return data["data"][0]["embedding"]
    except Exception as exc:  # noqa: BLE001
        raise NLPClientError(f"Unexpected OpenAI embed response: {data}") from exc


def generate_description(kind: str, hints: str) -> str:
    """Generate a clear, concise description for an event or project.

    kind: e.g. "event" or "project".
    hints: short details (title, goals, target audience, location, dates, etc.).
    """
    _require_api_key()
    url = f"{OPENAI_API_BASE}/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    system_msg = (
        "You are an assistant that writes concise, engaging descriptions for NGO "
        "events and projects. Use simple language, 3-6 sentences, and avoid emojis."
    )
    user_msg = (
        f"Write a description for an NGO {kind} using these details. "
        f"Keep it suitable for a public platform. Details: {hints}"
    )
    payload = {
        "model": OPENAI_MODEL_GENERATE,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        "temperature": 0.7,
        "max_tokens": 250,
    }
    resp = requests.post(url, json=payload, headers=headers, timeout=20)
    if resp.status_code != 200:
        raise NLPClientError(f"OpenAI generate error: {resp.status_code} {resp.text[:200]}")
    data = resp.json()
    try:
        return data["choices"][0]["message"]["content"].strip()
    except Exception as exc:  # noqa: BLE001
        raise NLPClientError(f"Unexpected OpenAI generate response: {data}") from exc
