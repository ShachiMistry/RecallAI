from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core import crud, db
from .. import schemas, models
from ..services.retriever import Retriever
from ..services.prompt_builder import PromptBuilder

router = APIRouter()

@router.get("/user/{user_id}", response_model=List[schemas.Memory])
def read_user_memories(user_id: int, db: Session = Depends(db.get_db)):
    return crud.get_user_memories(db, user_id=user_id)

@router.post("/create", response_model=schemas.Memory)
def create_memory(memory: schemas.MemoryCreate, db: Session = Depends(db.get_db)):
    return crud.create_memory(db, memory)

@router.post("/retrieve-context", response_model=schemas.RetrievalResponse)
def retrieve_context(request: schemas.RetrievalRequest, db: Session = Depends(db.get_db)):
    return Retriever.get_context(db, request)

@router.post("/build-prompt", response_model=schemas.PromptResponse)
def build_prompt(request: schemas.RetrievalRequest, db: Session = Depends(db.get_db)):
    # 1. Get the context (memories + summary)
    context = Retriever.get_context(db, request)
    
    # 2. Build the formatted prompt string
    formatted_prompt = PromptBuilder.build_system_context(
        memories=context.memories,
        summary=context.summary,
        user_message=request.current_message
    )
    
    return schemas.PromptResponse(prompt=formatted_prompt)

@router.patch("/{memory_id}/pin", response_model=schemas.Memory)
def pin_memory(memory_id: int, is_pinned: bool, db: Session = Depends(db.get_db)):
    db_memory = crud.update_memory_pin(db, memory_id=memory_id, is_pinned=is_pinned)
    if db_memory is None:
        raise HTTPException(status_code=404, detail="Memory not found")
    return db_memory

@router.delete("/{memory_id}")
def delete_memory(memory_id: int, db: Session = Depends(db.get_db)):
    db_memory = crud.delete_memory(db, memory_id=memory_id)
    if db_memory is None:
        raise HTTPException(status_code=404, detail="Memory not found")
    return {"message": "Memory deleted successfully"}
