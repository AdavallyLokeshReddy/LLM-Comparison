from ..config import GEMINI_API_KEY

async def call_gemini(prompt: str):
    if not GEMINI_API_KEY:
        return "Gemini API key not configured. Set GEMINI_API_KEY in the environment or .env file."
    return "Gemini response placeholder"