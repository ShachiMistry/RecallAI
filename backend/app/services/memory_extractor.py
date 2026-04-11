import re
from typing import List, Optional
from sqlalchemy.orm import Session
from ..core import crud
from .. import schemas, models

class MemoryExtractor:
    @staticmethod
    def extract_from_text(text: str, user_id: int) -> List[schemas.MemoryCreate]:
        memories = []
        
        # Rules definition: (pattern, memory_type)
        rules = [
            (r"(?i)i prefer ([\w\s]+)", "preference"),
            (r"(?i)i am building ([\w\s]+)", "project"),
            (r"(?i)my project (?:is|is about) ([\w\s]+)", "project"),
            (r"(?i)remember that ([\w\s\.,!\?]+)", "fact"),
        ]
        
        for pattern, m_type in rules:
            matches = re.finditer(pattern, text)
            for match in matches:
                content = match.group(0) # Store the whole phrase for context
                memories.append(schemas.MemoryCreate(
                    user_id=user_id,
                    content=content,
                    memory_type=m_type,
                    importance_score=0.7
                ))
                
        return memories

    @staticmethod
    def process_user_message(db: Session, message: models.Message, user_id: int):
        if message.role != "user":
            return
            
        extracted_memories = MemoryExtractor.extract_from_text(message.content, user_id)
        for mem_in in extracted_memories:
            crud.create_memory(db, mem_in)
