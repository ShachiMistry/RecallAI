import sys
import os
from sqlalchemy.orm import Session
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.core.db import SessionLocal, engine
from app import models, schemas
from app.services.memory_extractor import MemoryExtractor
from app.services.retriever import Retriever

# Ensure tables are created
models.Base.metadata.create_all(bind=engine)

def test_extraction_and_retrieval():
    db = SessionLocal()
    try:
        # 1. Create a user
        user = db.query(models.User).filter(models.User.username == "testuser").first()
        if not user:
            user = models.User(username="testuser")
            db.add(user)
            db.commit()
            db.refresh(user)
        
        # 2. Simulate a message
        text = "I prefer using dark mode in my IDE. Also, I am building a task management app."
        message = models.Message(session_id=1, role="user", content=text)
        # Note: In the real app, we'd save the message to DB first
        
        print(f"Processing message: {text}")
        MemoryExtractor.process_user_message(db, message, user.id)
        
        # 3. Check if memories were added
        memories = db.query(models.Memory).filter(models.Memory.user_id == user.id).all()
        print(f"Extracted {len(memories)} memories:")
        for m in memories:
            print(f"- [{m.memory_type}] {m.content}")
            
        # 4. Test retrieval
        request = schemas.RetrievalRequest(
            user_id=user.id,
            session_id="session_1",
            current_message="What should I use for my IDE theme?"
        )
        context = Retriever.get_context(db, request)
        print("\nRetrieved Context:")
        print(f"Summary: {context.summary}")
        print(f"Memories: {context.memories}")
        print(f"Notes: {context.notes}")
        
    finally:
        db.close()

if __name__ == "__main__":
    test_extraction_and_retrieval()
