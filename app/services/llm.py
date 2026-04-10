import os
from google import genai

# genai.configure(api_key=os.environ["GEMINI_API_KEY"])
cl = genai.Client()
# _model = genai.GenerativeModel("gemini-1.5-flash")


def generate_response(prompt: str) -> str:
    # response = _model.generate_content(prompt)
    response = cl.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
    )
    return response.text
