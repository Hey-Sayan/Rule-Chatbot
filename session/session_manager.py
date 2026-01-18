# session/session_manager.py

import uuid
from typing import Dict, Optional

from session.context_store import ConversationContext


class SessionManager:
    """
    Manages session lifecycle and context updates.
    """

    def __init__(self):
        # In-memory session store (can be replaced with Redis later)
        self._sessions: Dict[str, ConversationContext] = {}

    def get_session(
        self,
        user_id: str,
        session_id: Optional[str] = None,
    ) -> ConversationContext:
        """
        Retrieve an existing session or create a new one.
        """

        if session_id and session_id in self._sessions:
            return self._sessions[session_id]

        # Create new session
        new_session_id = session_id or str(uuid.uuid4())
        context = ConversationContext(
            session_id=new_session_id,
            user_id=user_id,
        )

        self._sessions[new_session_id] = context
        return context

    def update_session(
        self,
        session: ConversationContext,
        intent: str,
        message: str,
    ) -> None:
        """
        Update session context after a successful intent resolution.
        """

        session.update(
            message=message,
            intent=intent,
        )

    def destroy_session(self, session_id: str): 
        """
        Completely remove a session.
        """
        if session_id in self._sessions:
            del self._sessions[session_id]
