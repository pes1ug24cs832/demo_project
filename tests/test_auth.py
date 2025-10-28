"""Test module for the authentication functionality."""
import pytest
from ims import auth
from ims.auth import AuthError, UserRole

def test_create_user():
    """Test user creation."""
    # Test creating a normal user
    # TC-AUTH-01: Create normal user
    user = auth.create_user("testuser", "password123")
    assert user.username == "testuser"
    assert user.role == UserRole.USER
    
    # TC-AUTH-02: Create admin user
    admin = auth.create_user("admin", "admin123", UserRole.ADMIN)
    assert admin.username == "admin"
    assert admin.role == UserRole.ADMIN
    
    # TC-AUTH-03: Duplicate username
    with pytest.raises(AuthError):
        auth.create_user("testuser", "password456")

def test_authenticate_user():
    """Test user authentication."""
    # TC-AUTH-04: Valid credentials
    auth.create_user("auth_test", "password123")
    user = auth.authenticate_user("auth_test", "password123")
    assert user is not None
    assert user.username == "auth_test"
    
    # TC-AUTH-05: Invalid password
    user = auth.authenticate_user("auth_test", "wrongpass")
    assert user is None
    
    # TC-AUTH-06: Non-existent user
    user = auth.authenticate_user("nonexistent", "password123")
    assert user is None

def test_admin_check():
    """Test admin privilege checks."""
    # TC-AUTH-07: Admin check
    auth.create_user("admin_test", "admin123", UserRole.ADMIN)
    assert auth.is_admin("admin_test") is True
    
    # TC-AUTH-08: Non-admin check
    auth.create_user("user_test", "user123", UserRole.USER)
    assert auth.is_admin("user_test") is False