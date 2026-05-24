"""Application constants."""
from enum import Enum


class HTTPStatus(str, Enum):
    """HTTP status codes."""

    OK = "200"
    CREATED = "201"
    BAD_REQUEST = "400"
    UNAUTHORIZED = "401"
    FORBIDDEN = "403"
    NOT_FOUND = "404"
    INTERNAL_SERVER_ERROR = "500"


class UserRole(str, Enum):
    """User roles."""

    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class NotificationType(str, Enum):
    """WebSocket notification types."""

    MESSAGE = "message"
    ALERT = "alert"
    UPDATE = "update"
    ERROR = "error"


# Default values
DEFAULT_PAGE_SIZE = 20
DEFAULT_MAX_PAGE_SIZE = 100
DEFAULT_SORT_ORDER = "asc"
CACHE_TTL_SECONDS = 300
SESSION_TIMEOUT_MINUTES = 30

# Content types
CONTENT_TYPE_HTML = "text/html; charset=utf-8"
CONTENT_TYPE_JSON = "application/json"
CONTENT_TYPE_STREAM = "text/event-stream"

# Common error messages
ERROR_INVALID_CREDENTIALS = "Invalid email or password"
ERROR_USER_NOT_FOUND = "User not found"
ERROR_USER_EXISTS = "User already exists"
ERROR_INVALID_TOKEN = "Invalid or expired token"
ERROR_UNAUTHORIZED = "Unauthorized access"
ERROR_FORBIDDEN = "Forbidden"
ERROR_INTERNAL = "Internal server error"

# Success messages
SUCCESS_LOGIN = "Login successful"
SUCCESS_LOGOUT = "Logout successful"
SUCCESS_USER_CREATED = "User created successfully"
SUCCESS_USER_UPDATED = "User updated successfully"
SUCCESS_USER_DELETED = "User deleted successfully"
