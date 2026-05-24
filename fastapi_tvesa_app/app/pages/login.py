"""Login page."""
from app.layouts.auth_layout import auth_layout, login_form


def render_login_page() -> str:
    """
    Render login page.

    Returns:
        HTML string
    """
    form_html = login_form(action="/api/auth/login")

    return auth_layout(
        title="Sign In",
        content=form_html,
        subtitle="Welcome back! Please sign in to your account.",
        extra_css="<style>.auth-container { min-height: 100vh; display: flex; align-items: center; }</style>"
    )
