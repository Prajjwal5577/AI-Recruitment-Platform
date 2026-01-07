from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.application import Application
from app.schemas.application import ApplicationCreate, ApplicationResponse
from app.models.user import User
from app.core.deps import get_current_user
from app.core.roles import require_admin
from app.models.job import Job

router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


# =========================
# USER — APPLY TO JOB
# =========================
@router.post("/", response_model=ApplicationResponse)
def apply_job(
    data: ApplicationCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    job = db.query(Job).filter(Job.id == data.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # Prevent duplicate application
    existing = db.query(Application).filter(
        Application.job_id == data.job_id,
        Application.user_id == user.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Already applied to this job")

    app = Application(
        job_id=data.job_id,
        user_id=user.id,
        resume=data.resume
    )

    db.add(app)
    db.commit()
    db.refresh(app)

    return app


# =========================
# USER — VIEW MY APPLICATIONS
# =========================
@router.get("/me", response_model=list[ApplicationResponse])
def my_applications(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return db.query(Application).filter(Application.user_id == user.id).all()


# =========================
# ADMIN — VIEW ALL APPLICATIONS
# =========================
@router.get("/", response_model=list[ApplicationResponse])
def all_applications(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    return db.query(Application).all()
