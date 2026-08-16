from app.core.session_context import SessionContext


class SessionManager:
    """
    Manages active user sessions.
    """

    def __init__(self) -> None:
        self._sessions: dict[str, SessionContext] = {}

    def get_session(
        self,
        user_id: str = "default",
    ) -> SessionContext:
        """
        Return the active session for a user.
        Creates one if it doesn't exist.
        """

        if user_id not in self._sessions:
            self._sessions[user_id] = SessionContext(
                user_id=user_id,
            )

        return self._sessions[user_id]

    def clear_session(
        self,
        user_id: str = "default",
    ) -> None:
        """
        Remove a user's session.
        """

        self._sessions.pop(user_id, None)

    def clear_all(self) -> None:
        """
        Remove all active sessions.
        """

        self._sessions.clear()