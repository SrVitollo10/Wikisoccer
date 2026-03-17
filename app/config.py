import os
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "gemini-3-flash-preview"

def load_api_key():
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("No se encontró GOOGLE_API_KEY")

    return api_key