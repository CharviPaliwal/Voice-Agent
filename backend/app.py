from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.routes.lead_insights import router as lead_insights_router
from backend.routes.leads import router as lead_router
from backend.routes.calls import router as call_router
from backend.routes.twilio import router as twilio_router
from backend.routes.dashboard import router as dashboard_router
from backend.routes.call_history import router as call_history_router
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"

app = FastAPI(
    title="Sarah Voice Agent",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Routers
app.include_router(lead_router)
app.include_router(call_router)
app.include_router(twilio_router)
app.include_router(dashboard_router)
app.include_router(call_history_router)
app.include_router(lead_insights_router)
# Serve generated MP3 files
app.mount("/audio", StaticFiles(directory=str(AUDIO_DIR)), name="audio")


@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Sarah Voice Agent",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }