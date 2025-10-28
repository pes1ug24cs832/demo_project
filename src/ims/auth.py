"""Authentication module for the IMS application."""
import bcrypt
from typing import Optional, Callable
from functools import wraps

from . import User, UserRole
from .database import get_db


class AuthError(Exception):
    """Base class for authentication errors."""
    pass


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password against its hash."""
    return bcrypt.checkpw(password.encode(), password_hash.encode())


def authenticate_user(username: str, password: str) -> Optional[User]:
    """Authenticate a user with username and password."""
    with get_db() as db:
        user = db.query(User).filter(User.username == username).first()
        if user and verify_password(password, user.password_hash):
            return user
        return None


def create_user(username: str, password: str, role: UserRole = UserRole.USER) -> User:
    """Create a new user."""
    with get_db() as db:
        if db.query(User).filter(User.username == username).first():
            raise AuthError(f"Username {username} already exists")

        user = User(
            username=username,
            password_hash=hash_password(password),
            role=role
        )
        db.add(user)
        return user


def is_admin(username: str) -> bool:
    """Check if a user is an admin."""
    with get_db() as db:
        user = db.query(User).filter(User.username == username).first()
        return user is not None and user.role == UserRole.ADMIN


def require_admin(func: Callable) -> Callable:
    """Decorator to require admin privileges."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not is_admin(kwargs.get('username')):
            raise AuthError("Admin privileges required")
        return func(*args, **kwargs)
    return wrapper