from pydantic import BaseModel


# -------- USER APPLIES --------
class ApplicationCreate(BaseModel):
    job_id: int
    resume: str | None = None


# -------- RESPONSE --------
class ApplicationResponse(BaseModel):
    id: int
    job_id: int
    user_id: int
    resume: str | None = None

    class Config:
        from_attributes = True
