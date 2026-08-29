from pathlib import Path
from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.routes.lead_insights import router as lead_insights_router
from backend.routes.leads import router as lead_router
from backend.routes.calls import router as call_router
from backend.routes.twilio import router as twilio_router
from backend.routes.dashboard import router as dashboard_router
from backend.routes.call_history import router as call_history_router
from backend.routes.call_reports import router as call_reports_router
from backend.routes.platform import agent_router, billing_router, automation_router, analytics_router
from backend.services.automation_service import scheduler_loop
import asyncio
from fastapi.middleware.cors import CORSMiddleware
from backend.database.call_reports_schema import ensure_call_reports_table
from backend.services.tools.search_properties import load_properties

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    # The Call Intelligence migration is isolated and idempotent; it creates
    # only the new call_reports table and leaves existing tables/data intact.
    await ensure_call_reports_table()
    logger.info("call_reports_schema_ready")
    try:
        # Inventory is static JSON and is reused by every property lookup. Load
        # it before accepting calls so the first caller does not pay disk/JSON
        # parsing latency.
        property_count = len(load_properties())
        logger.info("property_inventory_warmed count=%s", property_count)
    except Exception:
        # A failed warm-up must not stop the service; normal lookup will retain
        # its existing error handling and operational logs.
        logger.exception("property_inventory_warmup_failed")
    scheduler_stop = asyncio.Event()
    scheduler_task = asyncio.create_task(scheduler_loop(scheduler_stop))
    try:
        yield
    finally:
        scheduler_stop.set()
        await scheduler_task

app = FastAPI(
    title="Batey Voice Agent",
    version="1.0.0",
    lifespan=lifespan,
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
app.include_router(call_reports_router)
app.include_router(lead_insights_router)
app.include_router(agent_router)
app.include_router(billing_router)
app.include_router(automation_router)
app.include_router(analytics_router)
# Serve generated MP3 files
app.mount("/audio", StaticFiles(directory=str(AUDIO_DIR)), name="audio")


@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Batey Voice Agent",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }
