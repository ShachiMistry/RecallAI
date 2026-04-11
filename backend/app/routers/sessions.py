from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core import crud, db
from .. import schemas
from ..services.summarizer import Summarizer

router = APIRouter()

@router.post("/", response_model=schemas.Session)
def create_session(session: schemas.SessionCreate, db: Session = Depends(db.get_db)):
    return crud.create_session(db=db, session=session)

@router.post("/{session_id}/summarize", response_model=schemas.Summary)
def summarize_session(session_id: str, db: Session = Depends(db.get_db)):
    # 1. Fetch last 10 messages
    messages = crud.get_messages(db, session_id=session_id, limit=10)
    
    # 2. Generate summary
    summary_text = Summarizer.summarize_messages(messages)
    
    # 3. Save to DB
    summary_in = schemas.SummaryCreate(session_id=session_id, content=summary_text)
    return crud.create_summary(db, summary_in)
