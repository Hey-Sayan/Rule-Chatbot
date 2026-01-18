# session/context_store.py

from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from datetime import datetime


@dataclass
class ConversationContext:
    """
    Minimal conversational context tracked per session.
    """

    session_id: str
    user_id: str

    # Last interaction
    last_message: Optional[str] = None
    last_intent: Optional[str] = None

    # Repetition tracking
    repeat_count: int = 0

    # Metadata
    language: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize context for logging or transport.
        """
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "last_message": self.last_message,
            "last_intent": self.last_intent,
            "repeat_count": self.repeat_count,
            "language": self.language,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def update(
        self,
        message: str,
        intent: str,
    ) -> None:
        """
        Update context with latest interaction.
        """

        if message == self.last_message:
            self.repeat_count += 1
        else:
            self.repeat_count = 0

        self.last_message = message
        self.last_intent = intent
        self.updated_at = datetime.utcnow()
