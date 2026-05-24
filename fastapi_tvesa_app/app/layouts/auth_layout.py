"""Authentication layout for login/register pages."""
from app.layouts.base import base_layout


def auth_layout(
    title: str,
    content: str,
    subtitle: str = "",
    extra_css: str = ""
) -> str:
    """
    Render authentication page layout.

    Args:
        title: Page title
        content: Page content HTML
        subtitle: Optional subtitle
        extra_css: Extra CSS

    Returns:
        Complete HTML page
    """
    auth_content = f"""
    <div class="auth-container">
        <div class="auth-box">
            <div class="auth-header">
                <h1 class="auth-title">{title}</h1>
                {f'<p class="auth-subtitle">{subtitle}</p>' if subtitle else ""}
            </div>
            <div class="auth-body">
                {content}
            </div>
        </div>
    </div>
    """

    return base_layout(
        title=title,
        content=auth_content,
        meta_description=f"{title} - Tvesa Dashboard",
        extra_css=f"""
    <link rel="stylesheet" href="/static/css/auth.css">
    {extra_css}
        """
    )


def login_form(action: str = "/api/auth/login") -> str:
    """
    Render login form.

    Args:
        action: Form submission URL

    Returns:
        HTML string
    """
    return f"""
    <form method="POST" action="{action}" class="auth-form">
        <div class="form-group">
            <label for="email">Email Address</label>
            <input 
                type="email" 
                id="email" 
                name="email" 
                class="form-control" 
                placeholder="your@email.com"
                required
            >
        </div>
        
        <div class="form-group">
            <label for="password">Password</label>
            <input 
                type="password" 
                id="password" 
                name="password" 
                class="form-control" 
                placeholder="••••••••"
                required
            >
        </div>
        
        <div class="form-group-checkbox">
            <input 
                type="checkbox" 
                id="remember" 
                name="remember"
            >
            <label for="remember">Remember me</label>
        </div>
        
        <button type="submit" class="btn btn-primary btn-block">
            Sign In
        </button>
        
        <div class="auth-footer">
            <p>Don't have an account? <a href="/register">Sign up</a></p>
            <p><a href="/forgot-password">Forgot password?</a></p>
        </div>
    </form>
    """


def register_form(action: str = "/api/auth/register") -> str:
    """
    Render registration form.

    Args:
        action: Form submission URL

    Returns:
        HTML string
    """
    return f"""
    <form method="POST" action="{action}" class="auth-form">
        <div class="form-group">
            <label for="full_name">Full Name</label>
            <input 
                type="text" 
                id="full_name" 
                name="full_name" 
                class="form-control" 
                placeholder="John Doe"
                required
            >
        </div>
        
        <div class="form-group">
            <label for="email">Email Address</label>
            <input 
                type="email" 
                id="email" 
                name="email" 
                class="form-control" 
                placeholder="your@email.com"
                required
            >
        </div>
        
        <div class="form-group">
            <label for="password">Password</label>
            <input 
                type="password" 
                id="password" 
                name="password" 
                class="form-control" 
                placeholder="••••••••"
                required
            >
        </div>
        
        <div class="form-group">
            <label for="password_confirm">Confirm Password</label>
            <input 
                type="password" 
                id="password_confirm" 
                name="password_confirm" 
                class="form-control" 
                placeholder="••••••••"
                required
            >
        </div>
        
        <div class="form-group-checkbox">
            <input 
                type="checkbox" 
                id="terms" 
                name="terms"
                required
            >
            <label for="terms">I agree to the Terms and Conditions</label>
        </div>
        
        <button type="submit" class="btn btn-primary btn-block">
            Create Account
        </button>
        
        <div class="auth-footer">
            <p>Already have an account? <a href="/login">Sign in</a></p>
        </div>
    </form>
    """
