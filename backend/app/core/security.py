"""Security and authentication utilities."""

import uuid


class SessionManager:
    """Manage anonymous user sessions."""
    
    @staticmethod
    def create_session() -> str:
        """Create anonymous session ID."""
        return str(uuid.uuid4())
    
    @staticmethod
    def validate_session(session_id: str) -> bool:
        """Check if session ID is valid UUID format."""
        try:
            uuid.UUID(session_id)
            return True
        except ValueError:
            return False
