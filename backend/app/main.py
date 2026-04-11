from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from .core.db import engine, get_db

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ContextBridge API")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
def read_root():
    return {"message": "Welcome to ContextBridge API"}

from .routers import sessions, messages, memories, users
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(sessions.router, prefix="/sessions", tags=["sessions"])
app.include_router(messages.router, prefix="/messages", tags=["messages"])
app.include_router(memories.router, prefix="/memories", tags=["memories"])
