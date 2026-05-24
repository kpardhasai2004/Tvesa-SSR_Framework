"""User service with mock data."""
from dataclasses import dataclass, asdict
from typing import Optional, List
import time
from app.services.auth import AuthService


@dataclass
class User:
    """User model."""

    id: int
    username: str
    email: str
    full_name: str
    password_hash: str
    role: str = "user"
    created_at: float = None
    is_active: bool = True

    def __post_init__(self) -> None:
        """Initialize created_at if not provided."""
        if self.created_at is None:
            self.created_at = time.time()


class UserService:
    """User management service with mock data."""

    # Mock database
    _users: dict[int, User] = {}
    _user_counter: int = 0

    @classmethod
    def _init_mock_data(cls) -> None:
        """Initialize mock user data."""
        if cls._users:
            return

        # Create mock users
        demo_users = [
            {
                "username": "admin",
                "email": "admin@example.com",
                "full_name": "Admin User",
                "password": "Admin@123",
                "role": "admin"
            },
            {
                "username": "john_doe",
                "email": "john@example.com",
                "full_name": "John Doe",
                "password": "John@123",
                "role": "user"
            },
            {
                "username": "jane_smith",
                "email": "jane@example.com",
                "full_name": "Jane Smith",
                "password": "Jane@123",
                "role": "user"
            },
        ]

        for user_data in demo_users:
            password = user_data.pop("password")
            password_hash = AuthService.hash_password(password)
            cls._create_user(
                **user_data,
                password_hash=password_hash
            )

    @classmethod
    def _create_user(
        cls,
        username: str,
        email: str,
        full_name: str,
        password_hash: str,
        role: str = "user"
    ) -> User:
        """Create a user in mock database."""
        cls._user_counter += 1
        user = User(
            id=cls._user_counter,
            username=username,
            email=email,
            full_name=full_name,
            password_hash=password_hash,
            role=role
        )
        cls._users[user.id] = user
        return user

    @classmethod
    def get_user_by_email(cls, email: str) -> Optional[User]:
        """Get user by email."""
        cls._init_mock_data()
        for user in cls._users.values():
            if user.email == email:
                return user
        return None

    @classmethod
    def get_user_by_id(cls, user_id: int) -> Optional[User]:
        """Get user by ID."""
        cls._init_mock_data()
        return cls._users.get(user_id)

    @classmethod
    def get_user_by_username(cls, username: str) -> Optional[User]:
        """Get user by username."""
        cls._init_mock_data()
        for user in cls._users.values():
            if user.username == username:
                return user
        return None

    @classmethod
    def get_all_users(cls, limit: int = 20, offset: int = 0) -> List:
        """Get all users with pagination."""
        cls._init_mock_data()
        users = list(cls._users.values())
        return users[offset : offset + limit]

    @classmethod
    def create_user(
        cls,
        username: str,
        email: str,
        full_name: str,
        password: str,
        role: str = "user"
    ) -> tuple[bool, Optional[User], Optional[str]]:
        """
        Create a new user.
        
        Returns:
            Tuple of (success, user, error_message)
        """
        cls._init_mock_data()

        # Check if user exists
        if cls.get_user_by_email(email):
            return False, None, "Email already registered"

        if cls.get_user_by_username(username):
            return False, None, "Username already taken"

        # Hash password and create user
        password_hash = AuthService.hash_password(password)
        user = cls._create_user(
            username=username,
            email=email,
            full_name=full_name,
            password_hash=password_hash,
            role=role
        )

        return True, user, None

    @classmethod
    def update_user(
        cls,
        user_id: int,
        **kwargs
    ) -> tuple[bool, Optional[User], Optional[str]]:
        """Update user information."""
        cls._init_mock_data()
        user = cls.get_user_by_id(user_id)

        if not user:
            return False, None, "User not found"

        # Update fields
        for key, value in kwargs.items():
            if hasattr(user, key) and key != "id" and key != "password_hash":
                setattr(user, key, value)

        return True, user, None

    @classmethod
    def delete_user(cls, user_id: int) -> tuple[bool, Optional[str]]:
        """Delete a user."""
        cls._init_mock_data()

        if user_id not in cls._users:
            return False, "User not found"

        del cls._users[user_id]
        return True, None

    @classmethod
    def to_dict(cls, user: User, include_password: bool = False) -> dict:
        """Convert user to dictionary."""
        data = asdict(user)
        if not include_password:
            data.pop("password_hash", None)
        return data
