import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .models import PromptRequest
from .services.openai_services import call_openai
from .services.claude_services import call_claude
from .services.gemini_services import call_gemini

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

import logging
logger = logging.getLogger("uvicorn.error")

@app.get("/")
async def health_check():
    return {"status": "ok"}

@app.post("/generate")
async def compare_llms(data: PromptRequest):
    prompt = data.prompt

    # run all model calls concurrently but allow exceptions to be returned
    results = await asyncio.gather(
        call_openai(prompt),
        call_claude(prompt),
        call_gemini(prompt),
        return_exceptions=True,
    )

    def _normalize(res):
        if isinstance(res, Exception):
            logger.exception("LLM call failed")
            return f"Error: {res}"
        return res

    results = list(map(_normalize, results))

    return {
        "openai_response": results[0],
        "claude_response": results[1],
        "gemini_response": results[2]
    }