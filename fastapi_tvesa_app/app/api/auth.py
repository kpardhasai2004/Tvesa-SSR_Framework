"""Authentication API routes."""
from typing import Optional
from fastapi import APIRouter, Request, HTTPException, status, Cookie, Form
from pydantic import BaseModel, EmailStr
from app.services.auth import AuthService
from app.services.users import UserService
from app.config.constants import (
    ERROR_INVALID_CREDENTIALS,
    ERROR_USER_NOT_FOUND,
    SUCCESS_LOGIN,
    SUCCESS_LOGOUT
)
from app.utils.validators import validate_email, validate_password


router = APIRouter(prefix="/api/auth", tags=["auth"])


class LoginRequest(BaseModel):
    """Login request model."""
    email: str
    password: str


class LoginResponse(BaseModel):
    """Login response model."""
    success: bool
    message: str
    token: Optional[str] = None
    user_id: Optional[int] = None


class LogoutResponse(BaseModel):
    """Logout response model."""
    success: bool
    message: str


from fastapi.responses import RedirectResponse


@router.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...)
):
    """
    Login user and create session cookie.
    """

    # Validate email
    if not validate_email(email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    # Find user
    user = UserService.get_user_by_email(email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=ERROR_INVALID_CREDENTIALS
        )

    # Verify password
    if not AuthService.verify_password(
        password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=ERROR_INVALID_CREDENTIALS
        )

    # Create token
    token = AuthService.create_token(
        user.id,
        user.username
    )

    # Redirect after login
    response = RedirectResponse(
        url="/dashboard",
        status_code=302
    )

    # Store token in cookie
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=False,  # True in production HTTPS
        samesite="lax",
        max_age=60 * 60 * 24
    )

    return response

@router.post("/logout", response_model=LogoutResponse)
async def logout(request: Request) -> LogoutResponse:
    """
    Logout user and invalidate token.

    Args:
        request: FastAPI request

    Returns:
        LogoutResponse
    """
    # Get token from header
    response = RedirectResponse(
        url="/login",
        status_code=302
    )

    response.delete_cookie("access_token")

    return response


@router.get("/me")
async def get_current_user(request: Request) -> dict:
    """
    Get current authenticated user information.

    Args:
        request: FastAPI request

    Returns:
        User information
    """
    # Check if user is authenticated
    user_payload = getattr(request.state, "user", None)
    if not user_payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    # Get user from database
    user = UserService.get_user_by_id(user_payload.get("user_id"))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ERROR_USER_NOT_FOUND
        )

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
        "is_active": user.is_active
    }


@router.post("/verify-token")
async def verify_token(request: Request, token: str) -> dict:
    """
    Verify if token is valid.

    Args:
        request: FastAPI request
        token: Token to verify

    Returns:
        Verification result
    """
    payload = AuthService.verify_token(token)

    if not payload:
        return {"valid": False}

    return {
        "valid": True,
        "user_id": payload.get("user_id"),
        "username": payload.get("username")
    }
