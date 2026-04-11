from typing import List
from .. import models, schemas

class Summarizer:
    @staticmethod
    def summarize_messages(messages: List[models.Message]) -> str:
        """
        Simple string-based summarization:
        Concatenates the role and first 50 characters of each message.
        """
        if not messages:
            return "No messages to summarize."
        
        # Sort messages by creation time (ascending) for chronological summary
        sorted_msgs = sorted(messages, key=lambda x: x.created_at)
        
        summary_lines = []
        for msg in sorted_msgs:
            preview = (msg.content[:50] + "...") if len(msg.content) > 50 else msg.content
            summary_lines.append(f"{msg.role.capitalize()}: {preview}")
        
        return " | ".join(summary_lines)
