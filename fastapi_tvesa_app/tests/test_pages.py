"""Page rendering tests."""
import pytest
from app.pages import home, login, dashboard, profile, settings


class TestHomePage:
    """Home page tests."""

    def test_home_page_renders(self):
        """Test home page rendering."""
        html = home.render_home_page()

        assert '<!DOCTYPE html>' in html
        assert 'Tvesa Dashboard' in html
        assert '/login' in html
        assert '/register' in html

    def test_home_page_contains_features(self):
        """Test home page contains feature section."""
        html = home.render_home_page()

        assert 'Features' in html
        assert 'Analytics' in html


class TestLoginPage:
    """Login page tests."""

    def test_login_page_renders(self):
        """Test login page rendering."""
        html = login.render_login_page()

        assert 'Sign In' in html
        assert 'email' in html
        assert 'password' in html

    def test_login_page_has_form(self):
        """Test login page has form."""
        html = login.render_login_page()

        assert '<form' in html
        assert 'action="/api/auth/login"' in html


class TestDashboardPage:
    """Dashboard page tests."""

    def test_dashboard_page_renders(self):
        """Test dashboard page rendering."""
        html = dashboard.render_dashboard_page(username="testuser")

        assert 'Dashboard' in html
        assert 'testuser' in html
        assert 'metrics' in html.lower()

    def test_dashboard_has_cards(self):
        """Test dashboard has metric cards."""
        html = dashboard.render_dashboard_page()

        assert 'Total Users' in html
        assert 'Revenue' in html


class TestProfilePage:
    """Profile page tests."""

    def test_profile_page_renders(self):
        """Test profile page rendering."""
        html = profile.render_profile_page(username="john", email="john@example.com")

        assert 'Profile' in html
        assert 'john' in html
        assert 'john@example.com' in html

    def test_profile_has_forms(self):
        """Test profile page has forms."""
        html = profile.render_profile_page()

        assert 'Change Password' in html
        assert 'Account Activity' in html


class TestSettingsPage:
    """Settings page tests."""

    def test_settings_page_renders(self):
        """Test settings page rendering."""
        html = settings.render_settings_page(username="testuser")

        assert 'Settings' in html
        assert 'General Settings' in html

    def test_settings_has_options(self):
        """Test settings page has configuration options."""
        html = settings.render_settings_page()

        assert 'Email Notifications' in html
        assert 'Privacy & Security' in html
