from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional
from dotenv import load_dotenv
import openai
import uuid
import logging
import os

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY not set in environment")

class ChatRequest(BaseModel):
    message: str
    system: Optional[str] = "You are a helpful assistant."
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)


class ChatResponse(BaseModel):
    reply: str
    request_id: str
    model_used: str
    tokens_used: int

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)

client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

MODEL = "qwen/qwen3-32b"

app = FastAPI(title="LLM Chat API")

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):

    request_id = str(uuid.uuid4())[:8]

    logger.info(f"[{request_id}] Received: {req.message[:60]}")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": req.system},
            {"role": "user", "content": req.message}
        ],
        temperature=req.temperature
    )

    reply = response.choices[0].message.content
    tokens = response.usage.total_tokens
    model_used = response.model

    logger.info(f"[{request_id}] Tokens used: {tokens}")

    return ChatResponse(
        reply=reply,
        request_id=request_id,
        model_used=model_used,
        tokens_used=tokens
    )

@app.get("/health")
def health():
    return {"status": "ok"}