from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from app.copilot import answer
app=FastAPI(title="Agentic RAG Copilot for Project Advisory and IT Support, HHG Showcase Demo")
class Chat(BaseModel): question:str
@app.get("/api/health")
def health(): return {"status":"ok","demo":"dummy data only"}
@app.post("/api/chat")
def chat(req:Chat): return answer(req.question)
@app.get("/",response_class=HTMLResponse)
def home(): return open("templates/index.html").read()
