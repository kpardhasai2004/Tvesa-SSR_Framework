"""Authentication middleware for session validation."""
from typing import Optional, Callable
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from app.services.auth import AuthService
from app.config.constants import ERROR_INVALID_TOKEN, ERROR_UNAUTHORIZED


class AuthMiddleware:
    """Authentication middleware for protecting routes."""

    EXCLUDED_PATHS = {
        "/",
        "/login",
        "/register",
        "/api/auth/login",
        "/api/auth/register",
        "/static",
        "/docs",
        "/openapi.json",
        "/redoc",
    }

    @staticmethod
    def is_path_excluded(path: str) -> bool:
        """
        Check whether auth should be skipped.
        """

        exact_paths = {
            "/",
            "/login",
            "/register",
            "/api/auth/login",
            "/api/auth/register",
            "/openapi.json",
        }

        prefix_paths = (
            "/static",
            "/docs",
            "/redoc",
        )

        if path in exact_paths:
            return True

        return any(path.startswith(prefix) for prefix in prefix_paths)

    @staticmethod
    async def get_current_user(request: Request):
        """
        Get authenticated user from request.
        """

        token = None

        # 1. Try Authorization header
        auth_header = request.headers.get("Authorization", "")

        if auth_header.startswith("Bearer "):
            token = auth_header.replace("Bearer ", "")

        # 2. Fallback to cookie auth
        if not token:
            token = request.cookies.get("access_token")

        if not token:
            return None

        # Check blacklist
        if AuthService.is_token_blacklisted(token):
            return None

        # Verify token
        return AuthService.verify_token(token)

    @staticmethod
    def create_auth_middleware() -> Callable:
        """
        Create authentication middleware.

        Returns:
            Middleware function
        """
        async def auth_middleware(request: Request, call_next: Callable) -> object:
            """Middleware function to validate authentication."""
            # Skip auth for excluded paths
            if AuthMiddleware.is_path_excluded(request.url.path):
                return await call_next(request)

            # Get current user
            user = await AuthMiddleware.get_current_user(request)

            if not user:
                return JSONResponse(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    content={"detail": ERROR_UNAUTHORIZED},
                )

            # Store user info in request state
            request.state.user = user
            return await call_next(request)

        return auth_middleware


def require_auth(f: Callable) -> Callable:
    """
    Decorator to require authentication for a route.

    Usage:
        @router.get("/protected")
        @require_auth
        async def protected_route(request: Request):
            user = request.state.user
            ...
    """
    async def wrapper(request: Request, *args, **kwargs):
        user = await AuthMiddleware.get_current_user(request)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=ERROR_UNAUTHORIZED,
            )
        request.state.user = user
        return await f(request, *args, **kwargs)

    return wrapper
