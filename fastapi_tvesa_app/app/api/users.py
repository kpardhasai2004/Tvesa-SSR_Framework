"""Users API routes."""
from typing import Optional
from fastapi import APIRouter, Request, HTTPException, status, Query
from pydantic import BaseModel, EmailStr
from app.services.users import UserService, User
from app.config.constants import (
    ERROR_USER_NOT_FOUND,
    ERROR_USER_EXISTS,
    SUCCESS_USER_CREATED,
    SUCCESS_USER_UPDATED,
    SUCCESS_USER_DELETED
)


router = APIRouter(prefix="/api/users", tags=["users"])


class UserCreate(BaseModel):
    """Create user request."""
    username: str
    email: EmailStr
    full_name: str
    password: str


class UserUpdate(BaseModel):
    """Update user request."""
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None


class UserResponse(BaseModel):
    """User response model."""
    id: int
    username: str
    email: str
    full_name: str
    role: str
    is_active: bool


@router.get("/", response_model=dict)
async def list_users(
    request: Request,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0)
) -> dict:
    """
    List all users with pagination.

    Args:
        request: FastAPI request
        limit: Number of users to return
        offset: Offset for pagination

    Returns:
        List of users and total count
    """
    users = UserService.get_all_users(limit=limit, offset=offset)

    return {
        "success": True,
        "data": [
            {
                "id": u.id,
                "username": u.username,
                "email": u.email,
                "full_name": u.full_name,
                "role": u.role,
                "is_active": u.is_active
            }
            for u in users
        ],
        "total": len(UserService._users),
        "limit": limit,
        "offset": offset
    }


@router.get("/{user_id}", response_model=dict)
async def get_user(request: Request, user_id: int) -> dict:
    """
    Get user by ID.

    Args:
        request: FastAPI request
        user_id: User ID

    Returns:
        User information
    """
    user = UserService.get_user_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ERROR_USER_NOT_FOUND
        )

    return {
        "success": True,
        "data": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "is_active": user.is_active
        }
    }


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_user(request: Request, user_data: UserCreate) -> dict:
    """
    Create a new user.

    Args:
        request: FastAPI request
        user_data: User creation data

    Returns:
        Created user
    """
    success, user, error = UserService.create_user(
        username=user_data.username,
        email=user_data.email,
        full_name=user_data.full_name,
        password=user_data.password
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error
        )

    return {
        "success": True,
        "message": SUCCESS_USER_CREATED,
        "data": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "is_active": user.is_active
        }
    }


@router.put("/{user_id}", response_model=dict)
async def update_user(
    request: Request,
    user_id: int,
    user_data: UserUpdate
) -> dict:
    """
    Update user information.

    Args:
        request: FastAPI request
        user_id: User ID to update
        user_data: Updated user data

    Returns:
        Updated user
    """
    update_dict = user_data.dict(exclude_unset=True)

    success, user, error = UserService.update_user(user_id, **update_dict)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=error
        )

    return {
        "success": True,
        "message": SUCCESS_USER_UPDATED,
        "data": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "is_active": user.is_active
        }
    }


@router.delete("/{user_id}", response_model=dict)
async def delete_user(request: Request, user_id: int) -> dict:
    """
    Delete a user.

    Args:
        request: FastAPI request
        user_id: User ID to delete

    Returns:
        Deletion confirmation
    """
    success, error = UserService.delete_user(user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=error
        )

    return {
        "success": True,
        "message": SUCCESS_USER_DELETED
    }
