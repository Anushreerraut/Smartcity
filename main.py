from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from build_city import build_city
from metrics import calculate_metrics
from pydantic import BaseModel
from ai_bot import get_ai_response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/generate-city")
def generate(population: int, green_percent: int, area: int):
    layout = build_city(population, green_percent)
    metrics = calculate_metrics(layout, area, population, green_percent)
    return {"layout": layout, "metrics": metrics}

class ChatRequest(BaseModel):
    message: str
    metrics: dict = None

@app.post("/chat")
def chat(request: ChatRequest):
    reply = get_ai_response(request.message, request.metrics)
    return {"reply": reply}