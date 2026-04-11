from typing import List, Optional
from .. import schemas

class PromptBuilder:
    @staticmethod
    def build_system_context(
        memories: List[str], 
        summary: Optional[str], 
        user_message: str
    ) -> str:
        """
        Constructs a compact, token-efficient prompt context.
        """
        
        sections = []
        
        # 1. Memories Section
        if memories:
            memo_block = "RELEVANT MEMORIES:\n" + "\n".join([f"- {m}" for m in memories])
            sections.append(memo_block)
            
        # 2. Conversation Summary
        if summary:
            summary_block = f"CONVERSATION SUMMARY:\n{summary}"
            sections.append(summary_block)
            
        # 3. Current Task/Message
        task_block = f"USER MESSAGE:\n{user_message}"
        sections.append(task_block)
        
        # Combine sections with double newlines
        prompt = "\n\n".join(sections)
        
        return prompt
