"""FastAPI server for the WanderLust Travel Agent."""
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent import run_agent

app = FastAPI(title="WanderLust Travel Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    history: list = []


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
def home():
    return {"status": "WanderLust Travel Agent API is running 🧳"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    reply = run_agent(req.message, req.history)
    return {"reply": reply}
