"""API endpoint tests."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.users import UserService
from app.services.auth import AuthService


client = TestClient(app)


class TestAuthAPI:
    """Authentication API tests."""

    def test_health_check(self):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"

    def test_login_success(self):
        """Test successful login."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "admin@example.com",
                "password": "Admin@123"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "token" in data

    def test_login_invalid_email(self):
        """Test login with invalid email format."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "invalid-email",
                "password": "Password@123"
            }
        )
        assert response.status_code == 400

    def test_login_wrong_password(self):
        """Test login with wrong password."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "admin@example.com",
                "password": "WrongPassword@123"
            }
        )
        assert response.status_code == 401

    def test_verify_token(self):
        """Test token verification."""
        # First login
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "admin@example.com",
                "password": "Admin@123"
            }
        )
        token = login_response.json()["token"]

        # Verify token
        response = client.post(
            "/api/auth/verify-token",
            json={"token": token}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True


class TestUsersAPI:
    """Users API tests."""

    def test_list_users(self):
        """Test listing users."""
        response = client.get("/api/users/")
        assert response.status_code == 200
        data = response.json()
        assert "success" in data
        assert "data" in data

    def test_get_user(self):
        """Test getting specific user."""
        response = client.get("/api/users/1")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data

    def test_get_nonexistent_user(self):
        """Test getting nonexistent user."""
        response = client.get("/api/users/9999")
        assert response.status_code == 404

    def test_create_user(self):
        """Test creating user."""
        response = client.post(
            "/api/users/",
            json={
                "username": "newuser",
                "email": "newuser@example.com",
                "full_name": "New User",
                "password": "NewPass@123"
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert data["data"]["username"] == "newuser"

    def test_create_duplicate_email(self):
        """Test creating user with duplicate email."""
        response = client.post(
            "/api/users/",
            json={
                "username": "anotheruser",
                "email": "admin@example.com",  # Already exists
                "full_name": "Another User",
                "password": "Pass@123"
            }
        )
        assert response.status_code == 400


class TestAnalyticsAPI:
    """Analytics API tests."""

    def test_dashboard_analytics(self):
        """Test dashboard analytics endpoint."""
        response = client.get("/api/analytics/dashboard")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data

    def test_trends(self):
        """Test trends endpoint."""
        response = client.get("/api/analytics/trends?metric=users&days=30")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data

    def test_invalid_metric(self):
        """Test trends with invalid metric."""
        response = client.get("/api/analytics/trends?metric=invalid")
        assert response.status_code == 422  # Validation error

    def test_funnel(self):
        """Test conversion funnel endpoint."""
        response = client.get("/api/analytics/funnel")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data

    def test_features(self):
        """Test feature usage endpoint."""
        response = client.get("/api/analytics/features")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_performance(self):
        """Test performance metrics endpoint."""
        response = client.get("/api/analytics/performance")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True


class TestPages:
    """Page rendering tests."""

    def test_home_page(self):
        """Test home page rendering."""
        response = client.get("/")
        assert response.status_code == 200
        assert b"Tvesa Dashboard" in response.content

    def test_login_page(self):
        """Test login page rendering."""
        response = client.get("/login")
        assert response.status_code == 200
        assert b"Sign In" in response.content

    def test_api_root(self):
        """Test API root endpoint."""
        response = client.get("/api")
        assert response.status_code == 200
        data = response.json()
        assert "service" in data
        assert "version" in data
