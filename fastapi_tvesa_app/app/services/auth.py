"""Authentication service with JWT and password hashing."""
import hashlib
import hmac
import secrets
import time
from typing import Optional
from datetime import datetime, timedelta
from app.config.settings import settings


class AuthService:
    """Authentication service for login/logout and token management."""

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash a password using PBKDF2.
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password string
        """
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt.encode('utf-8'),
            100000
        ).hex()
        return f"{salt}${pwd_hash}"

    @staticmethod
    def verify_password(password: str, hash_value: str) -> bool:
        """
        Verify a password against its hash.
        
        Args:
            password: Plain text password to verify
            hash_value: Stored hash value
            
        Returns:
            True if password matches hash
        """
        try:
            salt, pwd_hash = hash_value.split('$')
            pwd_hash_check = hashlib.pbkdf2_hmac(
                'sha256',
                password.encode('utf-8'),
                salt.encode('utf-8'),
                100000
            ).hex()
            return hmac.compare_digest(pwd_hash, pwd_hash_check)
        except (ValueError, AttributeError):
            return False

    @staticmethod
    def create_token(user_id: int, username: str) -> str:
        """
        Create a JWT-like token (simplified for demo).
        
        Args:
            user_id: User ID
            username: Username
            
        Returns:
            Token string
        """
        payload = {
            'user_id': user_id,
            'username': username,
            'exp': time.time() + (settings.jwt_expiration_hours * 3600),
            'iat': time.time()
        }
        
        # Simplified token creation (not cryptographically secure)
        import json
        import base64
        token_str = json.dumps(payload)
        token_b64 = base64.b64encode(token_str.encode()).decode()
        signature = hashlib.sha256(
            f"{token_b64}.{settings.secret_key}".encode()
        ).hexdigest()[:32]
        return f"{token_b64}.{signature}"

    @staticmethod
    def verify_token(token: str) -> Optional[dict]:
        """
        Verify and decode a JWT-like token.
        
        Args:
            token: Token string
            
        Returns:
            Decoded payload if valid, None otherwise
        """
        try:
            import json
            import base64
            
            parts = token.split('.')
            if len(parts) != 2:
                return None
            
            token_b64, signature = parts
            
            # Verify signature
            expected_sig = hashlib.sha256(
                f"{token_b64}.{settings.secret_key}".encode()
            ).hexdigest()[:32]
            
            if not hmac.compare_digest(signature, expected_sig):
                return None
            
            # Decode payload
            token_str = base64.b64decode(token_b64).decode()
            payload = json.loads(token_str)
            
            # Check expiration
            if payload.get('exp', 0) < time.time():
                return None
            
            return payload
        except Exception:
            return None

    @staticmethod
    def logout(token: str) -> None:
        """
        Logout user (invalidate token).
        In production, this would add token to blacklist.
        
        Args:
            token: Token to invalidate
        """
        # In memory token blacklist (not persisted)
        if not hasattr(AuthService, '_blacklist'):
            AuthService._blacklist = set()
        AuthService._blacklist.add(token)

    @staticmethod
    def is_token_blacklisted(token: str) -> bool:
        """Check if token is blacklisted."""
        if not hasattr(AuthService, '_blacklist'):
            return False
        return token in AuthService._blacklist
