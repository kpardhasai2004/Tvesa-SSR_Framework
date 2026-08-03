import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


def test_home_page_renders():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome back" in response.data
    assert b"Mock API data" in response.data
    assert b"theme-toggle" in response.data


def test_dashboard_page_renders():
    client = app.test_client()
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert b"Operations overview" in response.data
    assert b"Recent activity" in response.data


def test_home_page_has_polished_welcome_copy():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Live-looking UI" in response.data


def test_home_page_includes_theme_toggle_and_search_ui():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"theme-toggle" in response.data
    assert b"Search insights" in response.data
    assert b"Quick actions" in response.data


def test_home_page_sets_theme_state_attribute():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b'data-theme="dark"' in response.data
