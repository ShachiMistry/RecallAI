from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# Session Schemas
class SessionBase(BaseModel):
    id: str
    user_id: int
    title: Optional[str] = None

class SessionCreate(SessionBase):
    pass

class Session(SessionBase):
    created_at: datetime
    class Config:
        from_attributes = True

# Message Schemas
class MessageBase(BaseModel):
    role: str
    content: str

class MessageCreate(MessageBase):
    session_id: str

class Message(MessageBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# Summary Schemas
class SummaryBase(BaseModel):
    session_id: str
    content: str

class SummaryCreate(SummaryBase):
    pass

class Summary(SummaryBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# Memory Schemas
class MemoryBase(BaseModel):
    user_id: int
    content: str
    memory_type: Optional[str] = None
    importance_score: float = 0.7
    is_pinned: bool = False

class MemoryCreate(MemoryBase):
    pass

class Memory(MemoryBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# Retrieval Schemas
class RetrievalRequest(BaseModel):
    user_id: int
    session_id: str
    current_message: str

class RetrievalResponse(BaseModel):
    memories: List[str]
    summary: Optional[str] = None
    notes: Optional[str] = None

class PromptResponse(BaseModel):
    prompt: str
    token_estimate: Optional[int] = None # For future expansion
