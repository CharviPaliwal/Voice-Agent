from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


from routes.twilio import router as twilio_router

app = FastAPI(
    title="Sarah Voice Agent",
    version="1.0.0"
)
from routes.leads import router as lead_router

app.include_router(lead_router)
from routes.calls import router as call_router

app.include_router(call_router)

# Serve generated MP3 files
app.mount("/audio", StaticFiles(directory="audio"), name="audio")

app.include_router(twilio_router)



@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Sarah Voice Agent"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }