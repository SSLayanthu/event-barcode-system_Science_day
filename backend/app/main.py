from fastapi import FastAPI, Depends, HTTPException, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from . import crud, models
from .database import SessionLocal, init_db
from .schemas import ApplicantCreate, ApplicantOut, SessionCreate, AdminCreate, Token
from .email_utils import send_registration_email
from .config import BASE_URL
import os
from fastapi.security import OAuth2PasswordRequestForm
from .auth_utils import create_access_token, get_current_admin, get_db as get_db_dep
from datetime import timedelta
from .crud import get_admin_by_username, create_admin, verify_password

app = FastAPI(title='Event Barcode System')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/register', response_model=ApplicantOut)
def register(applicant: ApplicantCreate, db=Depends(get_db)):
    a = crud.create_applicant(db, applicant.name, applicant.email, applicant.session_id, applicant.question)
    barcode_abs = os.path.abspath(os.path.join(os.path.dirname(__file__), a.barcode_path))
    send_registration_email(a.email, a.name, f"Session {a.session_id}", barcode_abs, '')
    return a

@app.post('/verify-barcode/{applicant_id}')
def verify_barcode(applicant_id: str, db=Depends(get_db)):
    a = crud.mark_attended(db, applicant_id)
    if not a:
        raise HTTPException(status_code=404, detail='Applicant not found')
    return {"status": "ok", "applicant_id": a.applicant_id, "name": a.name, "is_attended": a.is_attended}

@app.post('/submit-feedback/{applicant_id}')
def submit_feedback(applicant_id: str, rating: int = 0, comments: str = '', db=Depends(get_db)):
    f = crud.submit_feedback(db, applicant_id, rating, comments)
    return {"status": "ok", "feedback_id": f.feedback_id}

# Auth endpoints
@app.post('/auth/signup')
def signup(admin: AdminCreate, db=Depends(get_db)):
    existing = get_admin_by_username(db, admin.username)
    if existing:
        raise HTTPException(status_code=400, detail='Username already exists')
    a = create_admin(db, admin.username, admin.password, is_super=True)
    return {"status":"ok", "username": a.username}

@app.post('/auth/login', response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    admin = get_admin_by_username(db, form_data.username)
    if not admin or not verify_password(form_data.password, admin.password_hash):
        raise HTTPException(status_code=401, detail='Incorrect username or password')
    access_token_expires = timedelta(minutes=int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '60')))
    access_token = create_access_token(data={"sub": admin.username}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}

# Admin endpoints (protected)
@app.post('/admin/create-session')
def admin_create_session(session: SessionCreate, current_admin=Depends(get_current_admin), db=Depends(get_db)):
    s = crud.create_session(db, session.session_id, session.title, session.date)
    return {"status":"ok", "session_id": s.session_id}

@app.get('/admin/list-sessions')
def list_sessions(current_admin=Depends(get_current_admin), db=Depends(get_db)):
    sessions = db.query(models.Session).all()
    return [{"session_id": s.session_id, "title": s.title, "date": s.date.isoformat() if s.date else None} for s in sessions]

@app.get('/admin/list-applicants/{session_id}')
def list_applicants(session_id: str, current_admin=Depends(get_current_admin), db=Depends(get_db)):
    apps = db.query(models.Applicant).filter(models.Applicant.session_id==session_id).all()
    return [{"applicant_id": a.applicant_id, "name": a.name, "email": a.email, "is_attended": a.is_attended} for a in apps]
