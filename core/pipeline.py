from typing import Dict, Any, Optional

from core.normalizer import normalize_text
from core.confidence import is_confident
from rules.rule_engine import RuleEngine
from ml.inference import MLInference
from session.session_manager import SessionManager
from core.router import route_intent
from observability.traces import trace_event
from utils.constants import SESSION_TERMINATION_KEYWORDS


class ChatbotPipeline:
    """
    Central orchestration layer for chatbot execution.

    Responsibilities:
    - Input normalization
    - Session lifecycle management
    - Rule-first intent execution
    - ML fallback with confidence gating
    - Deterministic fallback handling
    - System-level interception (e.g. session termination)
    """

    def __init__(
        self,
        rule_engine: RuleEngine,
        ml_engine: MLInference,
        session_manager: SessionManager,
    ):
        self.rule_engine = rule_engine
        self.ml_engine = ml_engine
        self.session_manager = session_manager

    def handle_message(
        self,
        user_id: str,
        raw_message: str,
        channel: str,
        session_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Main entry point for processing a user message.
        """

        # -------------------------------------------------
        # 1. Normalize input (Checklist #3)
        # -------------------------------------------------
        normalized_text = normalize_text(raw_message)

        # -------------------------------------------------
        # 2. System-level session termination interception
        # -------------------------------------------------
        if normalized_text in SESSION_TERMINATION_KEYWORDS:
            if session_id:
                self.session_manager.destroy_session(session_id)

            trace_event(
                event="session_terminated",
                intent="session_terminated",
                confidence=1.0,
                source="system",
            )

            return {
                "type": "message",
                "intent": "session_terminated",
                "message": "The conversation has been ended. You can start again anytime.",
            }

        # -------------------------------------------------
        # 3. Load or initialize session (Checklist #6)
        # -------------------------------------------------
        session = self.session_manager.get_session(
            user_id=user_id,
            session_id=session_id,
        )

        # -------------------------------------------------
        # 4. Rule-first execution (Checklist #4, #5)
        # -------------------------------------------------
        rule_result = self.rule_engine.match(
            text=normalized_text,
            session=session,
        )

        if rule_result is not None:
            trace_event(
                event="rule_matched",
                intent=rule_result.intent,
                confidence=rule_result.confidence,
                source="rules",
            )

            self.session_manager.update_session(
                session=session,
                intent=rule_result.intent,
                message=normalized_text,
            )

            return route_intent(
                intent=rule_result.intent,
                payload=rule_result.payload,
                session=session,
            )

        # -------------------------------------------------
        # 5. ML fallback (Checklist #8, gated)
        # -------------------------------------------------
        ml_prediction = self.ml_engine.predict(normalized_text)

        if ml_prediction and is_confident(ml_prediction.confidence):
            trace_event(
                event="ml_intent_matched",
                intent=ml_prediction.intent,
                confidence=ml_prediction.confidence,
                source="ml",
            )

            self.session_manager.update_session(
                session=session,
                intent=ml_prediction.intent,
                message=normalized_text,
            )

            return route_intent(
                intent=ml_prediction.intent,
                payload=ml_prediction.payload,
                session=session,
            )

        # -------------------------------------------------
        # 6. Deterministic fallback (Checklist #13, #20)
        # -------------------------------------------------
        trace_event(
            event="fallback_triggered",
            intent="fallback_unhandled",
            confidence=0.0,
            source="system",
        )

        return route_intent(
            intent="fallback_unhandled",
            payload=None,
            session=session,
        )
