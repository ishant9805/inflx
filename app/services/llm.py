import os
from google import genai

_client = None


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client()
    return _client


def reset_client():
    global _client
    _client = None


def generate_response(prompt: str) -> str:
    response = _get_client().models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
    )
    return response.text
