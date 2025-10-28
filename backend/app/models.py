from sqlalchemy import Column, String, Boolean, DateTime, Text, ForeignKey, Integer
from sqlalchemy.types import Integer as IntegerType
from .database import Base
import datetime

class Session(Base):
    __tablename__ = 'sessions'
    session_id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    date = Column(DateTime, default=datetime.datetime.utcnow)
    qr_registration_url = Column(String)
    qr_feedback_url = Column(String)

class Applicant(Base):
    __tablename__ = 'applicants'
    applicant_id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    session_id = Column(String, ForeignKey('sessions.session_id'))
    question = Column(Text, nullable=True)
    barcode_path = Column(String, nullable=True)
    is_attended = Column(Boolean, default=False)

class Feedback(Base):
    __tablename__ = 'feedback'
    feedback_id = Column(String, primary_key=True, index=True)
    applicant_id = Column(String, ForeignKey('applicants.applicant_id'))
    rating = Column(IntegerType, nullable=True)
    comments = Column(Text, nullable=True)

class Admin(Base):
    __tablename__ = 'admins'
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    is_super = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
