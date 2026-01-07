from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.job import Job
from app.schemas.job import JobCreate, JobResponse
from app.core.roles import require_admin
from app.models.user import User

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)

# -------------------------
# CREATE JOB (ADMIN ONLY)
# -------------------------
@router.post("/", response_model=JobResponse)
def create_job(
    job: JobCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    new_job = Job(
        title=job.title,
        description=job.description,
        company=job.company,
        created_by=admin.id
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


# -------------------------
# LIST ALL JOBS (PUBLIC)
# -------------------------
@router.get("/", response_model=list[JobResponse])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()
# -------------------------
# GET JOB BY ID (PUBLIC)
# -------------------------
@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job
