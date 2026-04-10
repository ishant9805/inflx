import os
import google.generativeai as genai

genai.configure(api_key=os.environ["GEMINI_API_KEY"])

_model = genai.GenerativeModel("gemini-1.5-flash")


def generate_response(prompt: str) -> str:
    response = _model.generate_content(prompt)
    return response.text
