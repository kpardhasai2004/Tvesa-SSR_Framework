"""Dashboard layout with sidebar and navigation."""
from typing import Optional
from app.layouts.base import base_layout
from app.components.navbar import Navbar, NavLink
from tvesa.core.renderer import render


def dashboard_layout(
    title: str,
    content: str,
    username: str = "",
    current_page: str = "dashboard",
    extra_css: str = ""
) -> str:
    """
    Render dashboard page layout with sidebar.

    Args:
        title: Page title
        content: Page content HTML
        username: Current user's username
        current_page: Current page identifier
        extra_css: Extra CSS

    Returns:
        Complete HTML page
    """
    # Navigation links
    nav_items = [
        NavLink(text="Dashboard", url="/dashboard", active=current_page == "dashboard", icon="icon-home"),
        NavLink(text="Analytics", url="/analytics", active=current_page == "analytics", icon="icon-chart"),
        NavLink(text="Users", url="/users", active=current_page == "users", icon="icon-users"),
        NavLink(text="Profile", url="/profile", active=current_page == "profile", icon="icon-user"),
        NavLink(text="Settings", url="/settings", active=current_page == "settings", icon="icon-settings"),
    ]

    # User menu
    user_menu = {
        "username": username,
        "menu_items": [
            {"label": "My Profile", "url": "/profile", "icon": "icon-user"},
            {"label": "Settings", "url": "/settings", "icon": "icon-settings"},
            {"label": "Help", "url": "/help", "icon": "icon-help"},
            {"label": "Logout", "url": "/api/auth/logout", "icon": "icon-logout"},
        ]
    }

    navbar = Navbar(
        brand="Tvesa Dashboard",
        links=nav_items,
        brand_url="/dashboard",
        user_menu=user_menu
    )

    dashboard_content = f"""
    <div class="dashboard-container">
        {render(navbar())}
        
        <div class="dashboard-wrapper">
            <aside class="sidebar">
                <nav class="sidebar-menu">
                    <div class="sidebar-section">
                        <h3 class="sidebar-title">Main</h3>
                        <ul>
                            <li><a href="/dashboard" class="{'active' if current_page == 'dashboard' else ''}">
                                <i class="icon-home"></i> Dashboard
                            </a></li>
                            <li><a href="/analytics" class="{'active' if current_page == 'analytics' else ''}">
                                <i class="icon-chart"></i> Analytics
                            </a></li>
                            <li><a href="/users" class="{'active' if current_page == 'users' else ''}">
                                <i class="icon-users"></i> Users
                            </a></li>
                        </ul>
                    </div>
                    
                    <div class="sidebar-section">
                        <h3 class="sidebar-title">Account</h3>
                        <ul>
                            <li><a href="/profile" class="{'active' if current_page == 'profile' else ''}">
                                <i class="icon-user"></i> Profile
                            </a></li>
                            <li><a href="/settings" class="{'active' if current_page == 'settings' else ''}">
                                <i class="icon-settings"></i> Settings
                            </a></li>
                        </ul>
                    </div>
                </nav>
            </aside>
            
            <main class="main-content">
                <div class="content-header">
                    <h1>{title}</h1>
                </div>
                <div class="content-body">
                    {content}
                </div>
            </main>
        </div>
    </div>
    """

    return base_layout(
        title=title,
        content=dashboard_content,
        extra_css=f"""
    <link rel="stylesheet" href="/static/css/dashboard.css">
    {extra_css}
        """
    )


def render_dashboard_card(
    title: str,
    content: str,
    footer: Optional[str] = None,
    classes: str = ""
) -> str:
    """
    Render dashboard card.

    Args:
        title: Card title
        content: Card content
        footer: Optional footer
        classes: Additional classes

    Returns:
        HTML string
    """
    footer_html = f'<div class="card-footer">{footer}</div>' if footer else ""
    return f"""
    <div class="dashboard-card {classes}">
        <div class="card-header">
            <h3 class="card-title">{title}</h3>
        </div>
        <div class="card-body">
            {content}
        </div>
        {footer_html}
    </div>
    """


def render_metric_card(
    label: str,
    value: str,
    change: Optional[str] = None,
    icon: str = "icon-chart"
) -> str:
    """
    Render metric card for dashboard.

    Args:
        label: Metric label
        value: Metric value
        change: Optional change percentage
        icon: Icon class

    Returns:
        HTML string
    """
    change_html = f'<span class="metric-change">{change}</span>' if change else ""
    return f"""
    <div class="metric-card">
        <div class="metric-icon">
            <i class="{icon}"></i>
        </div>
        <div class="metric-content">
            <p class="metric-label">{label}</p>
            <p class="metric-value">{value}</p>
            {change_html}
        </div>
    </div>
    """
