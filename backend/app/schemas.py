from pydantic import BaseModel
from typing import Optional

class SessionCreate(BaseModel):
    session_id: str
    title: str
    date: Optional[str] = None

class ApplicantCreate(BaseModel):
    name: str
    email: str
    session_id: str
    question: Optional[str] = None

class ApplicantOut(BaseModel):
    applicant_id: str
    name: str
    email: str
    session_id: str
    is_attended: bool

    class Config:
        orm_mode = True

# Auth schemas
class AdminCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
