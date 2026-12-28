from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

from app.copilot import answer

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "templates" / "assets"
ASSET_TYPES = {
    "favicon.svg": "image/svg+xml",
    "favicon.ico": "image/x-icon",
    "favicon-16.png": "image/png",
    "favicon-32.png": "image/png",
    "apple-touch-icon.png": "image/png",
    "icon-192.png": "image/png",
    "icon-512.png": "image/png",
    "site.webmanifest": "application/manifest+json",
}

app = FastAPI(title="Agentic RAG Copilot for Project Advisory and IT Support, HHG Showcase Demo")


class Chat(BaseModel):
    question: str


@app.get("/api/health")
def health():
    return {"status": "ok", "demo": "dummy data only"}


@app.post("/api/chat")
def chat(req: Chat):
    return answer(req.question)


@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE / "templates" / "index.html").read_text(encoding="utf-8")


def asset_response(name: str) -> FileResponse:
    if name not in ASSET_TYPES:
        raise HTTPException(status_code=404, detail="Asset not found")
    path = ASSETS / name
    if not path.is_file():
        # Binary icons are generated locally, fall back to the SVG mark so the
        # browser tab still shows the favicon from a fresh clone.
        svg = ASSETS / "favicon.svg"
        if name != "favicon.svg" and svg.is_file():
            return FileResponse(svg, media_type="image/svg+xml")
        raise HTTPException(status_code=404, detail="Asset not found")
    return FileResponse(path, media_type=ASSET_TYPES[name])


@app.get("/favicon.ico")
def favicon_ico():
    return asset_response("favicon.ico")


@app.get("/favicon.svg")
def favicon_svg():
    return asset_response("favicon.svg")


@app.get("/site.webmanifest")
def web_manifest():
    return asset_response("site.webmanifest")


@app.get("/assets/{name}")
def asset(name: str):
    return asset_response(name)
