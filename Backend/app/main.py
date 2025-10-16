from fastapi import FastAPI
from app.routes import analyze, health
from app.models_loader import load_models
import logging

# logger = logging.getLogger("uvicorn.error")

app = FastAPI(title="Legal Document Analyzer", version="1.0")


from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.on_event("startup")
async def startup_event():
    # Load models and store in app.state
    classifier, tokenizer, summarizer, device = load_models()
    if classifier is None or summarizer is None:
        logger.error("❌ Models failed to load. Check logs.")
    app.state.MODEL = classifier
    app.state.TOKENIZER = tokenizer
    app.state.SUMMARIZER = summarizer
    app.state.DEVICE = device

# Register routers
app.include_router(health.router)
app.include_router(analyze.router)

@app.get("/")
def root():
    return {"message": "Legal Document Analyzer API is running 🚀"}
