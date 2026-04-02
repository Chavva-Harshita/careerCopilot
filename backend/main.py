"""
CareerCopilot AI - FastAPI Backend
Main application entry point
"""

from dotenv import load_dotenv  # load .env before anything else

load_dotenv()  # reads OPENAI_API_KEY (and any other vars) from .env

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import resume, analyze

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------

app = FastAPI(
    title="CareerCopilot AI",
    description="AI-powered career assistant – resume parsing & analysis",
    version="0.2.0",
)

# Allow all origins in development (lock this down in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------

app.include_router(resume.router,  prefix="/api", tags=["Resume"])
app.include_router(analyze.router, prefix="/api", tags=["Analyze"])


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------

@app.get("/", tags=["Health"])
def root():
    """Simple health-check endpoint."""
    return {"status": "ok", "message": "CareerCopilot AI backend is running 🚀"}
