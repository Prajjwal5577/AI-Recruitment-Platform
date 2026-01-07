from pydantic import BaseModel

class JobCreate(BaseModel):
    title: str
    description: str
    company: str

class JobResponse(JobCreate):
    id: int
    created_by: int

    class Config:
        from_attributes = True
