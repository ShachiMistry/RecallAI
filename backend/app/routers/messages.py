from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..core import crud, db
from .. import schemas
from ..services.memory_extractor import MemoryExtractor

router = APIRouter()

@router.post("/", response_model=schemas.Message)
def create_message(message: schemas.MessageCreate, db: Session = Depends(db.get_db)):
    # 1. Store the message
    db_message = crud.create_message(db=db, message=message)
    
    # 2. Find the user_id associated with this session
    session = crud.get_session(db, session_id=message.session_id)
    if session:
        # 3. Trigger memory extraction (rule-based)
        MemoryExtractor.process_user_message(db, db_message, session.user_id)
    
    return db_message
