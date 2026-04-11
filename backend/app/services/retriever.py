import datetime
from sqlalchemy.orm import Session
from typing import List, Dict
from .. import models, schemas
from ..core import crud

class Retriever:
    @staticmethod
    def get_context(db: Session, request: schemas.RetrievalRequest) -> schemas.RetrievalResponse:
        user_id = request.user_id
        session_id = request.session_id
        message_text = request.current_message.lower()
        
        # 1. Fetch Candidates
        # - Pinned memories
        pinned = db.query(models.Memory).filter(
            models.Memory.user_id == user_id, 
            models.Memory.is_pinned == True
        ).all()
        
        # - Recent memories (last 20)
        recent = db.query(models.Memory).filter(
            models.Memory.user_id == user_id
        ).order_by(models.Memory.created_at.desc()).limit(20).all()
        
        # 2. Latest Summary
        latest_summary = crud.get_latest_summary(db, session_id)
        summary_text = latest_summary.content if latest_summary else None
        
        # 3. Scoring & Ranking
        # We merge pinned and recent, deduplicating by ID
        candidates = {m.id: m for m in (pinned + recent)}
        scored_candidates = []
        
        now = datetime.datetime.utcnow()
        
        for mid, m in candidates.items():
            # Base Score: Importance (0-1 range, default 0.7)
            importance = m.importance_score or 0.7
            
            # Recency Score: 1 / (1 + hours since creation)
            # Ensure m.created_at is naive for comparison
            created_at = m.created_at.replace(tzinfo=None) if m.created_at.tzinfo else m.created_at
            delta = now - created_at
            hours = delta.total_seconds() / 3600
            recency = 1.0 / (1.0 + hours)
            
            # Keyword Boost: +0.5 if message tokens match memory content
            keyword_boost = 0.0
            tokens = [t for t in message_text.split() if len(t) > 3] 
            for token in tokens:
                if token in m.content.lower():
                    keyword_boost += 0.5
                    break 
            
            # Pinned Boost: +1.0
            pinned_boost = 1.0 if m.is_pinned else 0.0
            
            # Combine scores (70% Importance, 30% Recency + Boosts)
            final_score = (importance * 0.7) + (recency * 0.3) + keyword_boost + pinned_boost
            scored_candidates.append((m, final_score))
            
        # Sort by score descending
        scored_candidates.sort(key=lambda x: x[1], reverse=True)
        top_memories = [m.content for m, score in scored_candidates[:5]]
        
        # Notes for transparency
        notes = f"Retrieved {len(top_memories)} memories. "
        if any(m.is_pinned for m, s in scored_candidates[:5]): notes += "Includes pinned items. "
        
        return schemas.RetrievalResponse(
            memories=top_memories,
            summary=summary_text,
            notes=notes
        )
