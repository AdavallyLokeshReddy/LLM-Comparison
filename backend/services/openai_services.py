import asyncio
import openai
from ..config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

async def call_openai(prompt: str):
    """Call OpenAI's ChatCompletion in a thread to remain compatible with sync SDKs.
    Returns the assistant content as a string or raises an exception.
    If the API key is missing, returns a helpful message instead of raising.
    """
    if not OPENAI_API_KEY:
        return "OpenAI API key not configured. Set OPENAI_API_KEY in the environment or .env file."

    def _sync_call():
        return openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )

    try:
        response = await asyncio.to_thread(_sync_call)
        # support both dict-style and object-style responses
        choice = response.get("choices", [{}])[0]
        # choice may contain 'message' (dict) or 'text'
        if isinstance(choice.get("message"), dict):
            return choice["message"].get("content", "")
        return choice.get("text", "")
    except Exception as e:
        # propagate or return a helpful message
        return f"OpenAI error: {e}"