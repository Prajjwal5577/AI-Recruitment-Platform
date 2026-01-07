from fastapi import FastAPI
from dotenv import load_dotenv
from pathlib import Path
import os

# -------------------------------------------------
# Load .env BEFORE importing anything else
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)
print("ALL ENV VARS:", dict(os.environ))

# -------------------------------------------------
# Import routers AFTER env is loaded
# -------------------------------------------------
from app.api.auth import router as auth_router
from app.api.admin import router as admin_router
from app.api.jobs import router as jobs_router
from app.api.application import router as application_router   # ⭐ NEW



print("MAIN APP LOADING")

# -------------------------------------------------
# Create FastAPI app
# -------------------------------------------------
app = FastAPI(title="AI Recruitment Platform")

# -------------------------------------------------
# Make sure tables exist
# (Safe even if Alembic is also used)
# -------------------------------------------------
from app.db.database import engine
from app.models.user import User
from app.models.job import Job
from app.models.application import Application   # ⭐ NEW

User.metadata.create_all(bind=engine)
Job.metadata.create_all(bind=engine)
Application.metadata.create_all(bind=engine)

# -------------------------------------------------
# Register Routers
# -------------------------------------------------
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(jobs_router)
app.include_router(application_router)   # ⭐ NEW

# -------------------------------------------------
# Health Check
# -------------------------------------------------
@app.get("/health")
def health():
    return {"status": "Backend running"}
