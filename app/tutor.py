from google import genai
from app.config import load_api_key, MODEL_NAME
from app.prompt_builder import build_prompt


class SoccerTutor:
    def __init__(self):
        api_key = load_api_key()
        self.client = genai.Client(api_key=api_key)

    def respond(self, user_text):
        football_words = [
            "futbol", "fútbol", "gol", "messi", "cristiano",
            "liga", "mundial", "jugador", "portero",
            "defensa", "ataque", "penal", "champions"
        ]

        if not any(word in user_text.lower() for word in football_words):
            return "Solo me especializo en fútbol ⚽. No respondo otros temas."

        prompt = build_prompt(user_text)

        try:
            result = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if hasattr(result, "text"):
                return result.text.strip()

            return "No pude generar respuesta."

        except Exception as e:
            if "429" in str(e):
                return "⚠️ Cuota agotada temporalmente. Intenta en unos segundos."

            if "404" in str(e):
                return "⚠️ Ese modelo no está disponible en tu API actual."

            return f"Error: {e}"