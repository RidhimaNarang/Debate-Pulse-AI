from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from .analyzer import analyze_text
from .database import save_analysis, list_analyses

load_dotenv()
app = FastAPI(title="DebatePulse AI API", version="1.0.0",
              description="Exploratory debate-text analysis using a transparent NLP baseline.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=20, max_length=10000)

@app.get("/health")
def health():
    return {"status": "ok", "service": "DebatePulse API"}

@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    try:
        result = analyze_text(request.text)
        try:
            save_analysis(request.text, result)
        except Exception:
            pass
        return result
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.get("/history")
def history():
    try:
        items = list_analyses()
        if items is None:
            raise HTTPException(status_code=503, detail="Configure MONGODB_URI to enable history.")
        return items
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {exc}")
