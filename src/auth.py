import logging
import os
import secrets

from fastapi import Cookie, Request
from fastapi.responses import RedirectResponse

logger = logging.getLogger(__name__)

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin")

if ADMIN_USERNAME == "admin" and ADMIN_PASSWORD == "admin":
    logger.warning(
        "Using default admin credentials. Set ADMIN_USERNAME and "
        "ADMIN_PASSWORD environment variables for production."
    )

_active_sessions: set[str] = set()

SESSION_COOKIE = "session_token"


def verify_credentials(username: str, password: str) -> bool:
    """Check if the provided credentials match the admin account."""
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD


def create_session() -> str:
    """Create a new session token and store it."""
    token = secrets.token_hex(32)
    _active_sessions.add(token)
    return token


def destroy_session(token: str) -> None:
    """Remove a session token."""
    _active_sessions.discard(token)


def is_authenticated(session_token: str | None = Cookie(default=None)) -> bool:
    """Check if the session token is valid."""
    return session_token is not None and session_token in _active_sessions


def require_auth(request: Request) -> RedirectResponse | None:
    """Dependency that redirects to login if not authenticated."""
    token = request.cookies.get(SESSION_COOKIE)
    if token is None or token not in _active_sessions:
        return RedirectResponse(url="/admin/login", status_code=303)
    return None
