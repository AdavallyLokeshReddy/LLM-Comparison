from ..config import CLAUDE_API_KEY


async def call_claude(prompt: str):
    if not CLAUDE_API_KEY:
        return "Claude API key not configured. Set CLAUDE_API_KEY in the environment or .env file."
    return "Claude response placeholder"