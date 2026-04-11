import re
from typing import List, Optional
from sqlalchemy.orm import Session
from .. import crud, schemas

class MemoryService:
    @staticmethod
    def extract_memories(content: str) -> List[str]:
        """Simple rule-based memory extraction."""
        patterns = [
            r"(?i)my name is ([\w\s]+)",
            r"(?i)i am a ([\w\s]+)",
            r"(?i)i live in ([\w\s]+)",
            r"(?i)i work (?:at|for) ([\w\s]+)",
            r"(?i)i prefer ([\w\s]+)",
            r"(?i)i like ([\w\s]+)",
            r"(?i)my favorite ([\w\s]+) is ([\w\s]+)",
            r"(?i)remember that ([\w\s\.,!\?]+)",
        ]
        
        memories = []
        for pattern in patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                # Store the whole matching phrase as the memory for now
                memories.append(match.group(0))
        
        return memories

    @staticmethod
    def process_message(db: Session, session_id: str, role: str, content: str):
        """Extract and store memories from user messages."""
        if role == "user":
            extracted = MemoryService.extract_memories(content)
            for mem_text in extracted:
                memory_in = schemas.MemoryCreate(
                    content=mem_text,
                    session_id=session_id
                )
                crud.create_memory(db, memory_in)
        return True

class SummarizationService:
    @staticmethod
    def summarize(messages: List[schemas.Message]) -> str:
        """Simple summarization (top 3 messages for now)."""
        if not messages:
            return ""
        
        # In a real app, this would call an LLM. 
        # For MVP, we'll just take the first user message and assistant response.
        summary_parts = []
        for msg in messages[:5]:
            role_name = "User" if msg.role == "user" else "Assistant"
            content_preview = (msg.content[:50] + "...") if len(msg.content) > 50 else msg.content
            summary_parts.append(f"{role_name}: {content_preview}")
        
        return " | ".join(summary_parts)
