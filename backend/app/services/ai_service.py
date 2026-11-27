import base64
import json
from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_MODEL

def ai_enabled() -> bool:
    return bool(OPENAI_API_KEY)

def _client():
    if not ai_enabled():
        return None
    return OpenAI(api_key=OPENAI_API_KEY)

def ask_text(system: str, prompt: str) -> str | None:
    client = _client()
    if client is None:
        return None
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content or ""

def ask_image(system: str, prompt: str, image_bytes: bytes, mime: str) -> str | None:
    client = _client()
    if client is None:
        return None
    encoded = base64.b64encode(image_bytes).decode("utf-8")
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {
                    "url": f"data:{mime};base64,{encoded}",
                    "detail": "auto"
                }},
            ]},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or ""

def ask_images(system: str, prompt: str, images: list[bytes]) -> str | None:
    client = _client()
    if client is None:
        return None
    content = [{"type": "text", "text": prompt}]
    for frame in images[:6]:
        encoded = base64.b64encode(frame).decode("utf-8")
        content.append({"type": "image_url", "image_url": {
            "url": f"data:image/jpeg;base64,{encoded}", "detail": "low"
        }})
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": content},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or ""
