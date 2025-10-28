from .database import SessionLocal, init_db
from . import models
from .barcode_utils import generate_applicant_id, generate_barcode_png, generate_qr_for_session
from uuid import uuid4
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

init_db()

def create_session(db, session_id, title, date=None):
    s = models.Session(session_id=session_id, title=title, date=date)
    db.add(s); db.commit(); db.refresh(s)
    # generate QR files (saved to static)
    try:
        generate_qr_for_session(session_id, 'register')
        generate_qr_for_session(session_id, 'feedback')
    except Exception as e:
        print('QR generation warning:', e)
    return s

def create_applicant(db, name, email, session_id, question=None):
    aid = generate_applicant_id()
    barcode_rel = generate_barcode_png(aid)
    a = models.Applicant(applicant_id=aid, name=name, email=email, session_id=session_id, question=question, barcode_path=barcode_rel)
    db.add(a); db.commit(); db.refresh(a)
    return a

def get_applicant(db, applicant_id):
    return db.query(models.Applicant).filter(models.Applicant.applicant_id==applicant_id).first()

def mark_attended(db, applicant_id):
    a = get_applicant(db, applicant_id)
    if not a: return None
    a.is_attended = True
    db.commit(); db.refresh(a)
    return a

def submit_feedback(db, applicant_id, rating, comments):
    fid = str(uuid4())
    f = models.Feedback(feedback_id=fid, applicant_id=applicant_id, rating=rating, comments=comments)
    db.add(f); db.commit(); db.refresh(f)
    return f

# Admin helpers
def get_admin_by_username(db, username):
    return db.query(models.Admin).filter(models.Admin.username==username).first()

def create_admin(db, username, password, is_super=False):
    hashed = pwd_context.hash(password)
    admin = models.Admin(username=username, password_hash=hashed, is_super=is_super)
    db.add(admin); db.commit(); db.refresh(admin)
    return admin

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)
