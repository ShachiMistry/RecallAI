from sqlalchemy.orm import Session
from .. import models, schemas

# User operations
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(username=user.username)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Session operations
def get_session(db: Session, session_id: str):
    return db.query(models.Session).filter(models.Session.id == session_id).first()

def create_session(db: Session, session: schemas.SessionCreate):
    db_session = models.Session(**session.model_dump())
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

# Message operations
def get_messages(db: Session, session_id: str, limit: int = 100):
    return db.query(models.Message).filter(models.Message.session_id == session_id).order_by(models.Message.created_at.desc()).limit(limit).all()

def create_message(db: Session, message: schemas.MessageCreate):
    db_message = models.Message(**message.model_dump())
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

# Summary operations
def create_summary(db: Session, summary: schemas.SummaryCreate):
    db_summary = models.Summary(**summary.model_dump())
    db.add(db_summary)
    db.commit()
    db.refresh(db_summary)
    return db_summary

def get_latest_summary(db: Session, session_id: str):
    return db.query(models.Summary).filter(models.Summary.session_id == session_id).order_by(models.Summary.created_at.desc()).first()

# Memory operations
def get_user_memories(db: Session, user_id: int):
    return db.query(models.Memory).filter(models.Memory.user_id == user_id).all()

def create_memory(db: Session, memory: schemas.MemoryCreate):
    db_memory = models.Memory(**memory.model_dump())
    db.add(db_memory)
    db.commit()
    db.refresh(db_memory)
    return db_memory

def update_memory_pin(db: Session, memory_id: int, is_pinned: bool):
    db_memory = db.query(models.Memory).filter(models.Memory.id == memory_id).first()
    if db_memory:
        db_memory.is_pinned = is_pinned
        db.commit()
        db.refresh(db_memory)
    return db_memory

def delete_memory(db: Session, memory_id: int):
    db_memory = db.query(models.Memory).filter(models.Memory.id == memory_id).first()
    if db_memory:
        db.delete(db_memory)
        db.commit()
    return db_memory
