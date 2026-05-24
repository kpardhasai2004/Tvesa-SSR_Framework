"""Dashboard page."""
from typing import Optional
from app.layouts.dashboard_layout import (
    dashboard_layout,
    render_dashboard_card,
    render_metric_card
)
from app.services.analytics import AnalyticsService


def render_dashboard_page(username: str = "User") -> str:
    """
    Render main dashboard page.

    Args:
        username: Current user's username

    Returns:
        HTML string
    """
    metrics = AnalyticsService.get_dashboard_metrics()
    user_trend = AnalyticsService.get_user_trend(30)
    revenue_trend = AnalyticsService.get_revenue_trend(30)

    # Render metrics cards
    metrics_html = f"""
    <div class="metrics-grid">
        {render_metric_card('Total Users', f"{metrics.total_users:,}", icon='icon-users')}
        {render_metric_card('Active Sessions', f"{metrics.active_sessions}", icon='icon-activity')}
        {render_metric_card('Revenue', f"${metrics.revenue:,.2f}", f"+{metrics.growth_rate*100:.1f}%", icon='icon-dollar')}
        {render_metric_card('Conversion Rate', f"{metrics.conversion_rate*100:.2f}%", icon='icon-target')}
    </div>
    """

    # User trend chart
    user_trend_data = [
        f"{{x: '{p.timestamp}', y: {p.value}}}" 
        for p in user_trend[-14:]  # Last 14 days
    ]

    # Revenue trend chart
    revenue_trend_data = [
        f"{{x: '{p.timestamp}', y: {p.value}}}" 
        for p in revenue_trend[-14:]  # Last 14 days
    ]

    content = f"""
    {metrics_html}
    
    <div class="dashboard-row">
        {render_dashboard_card(
            title='User Growth (Last 30 Days)',
            content=f'''
            <div id="user-chart" class="chart-container">
                <canvas id="userCanvas"></canvas>
            </div>
            <script>
                // Chart data: {user_trend_data}
                console.log('User trend data loaded');
            </script>
            ''',
            classes='dashboard-chart-card'
        )}
        
        {render_dashboard_card(
            title='Revenue Trend (Last 30 Days)',
            content=f'''
            <div id="revenue-chart" class="chart-container">
                <canvas id="revenueCanvas"></canvas>
            </div>
            <script>
                // Chart data: {revenue_trend_data}
                console.log('Revenue trend data loaded');
            </script>
            ''',
            classes='dashboard-chart-card'
        )}
    </div>

    <div class="dashboard-row">
        {render_dashboard_card(
            title='Quick Stats',
            content='''
            <div class="stats-list">
                <div class="stat-item">
                    <span class="stat-label">Last 24h Growth</span>
                    <span class="stat-value">+12.5%</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">Avg Session Duration</span>
                    <span class="stat-value">5m 42s</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">Bounce Rate</span>
                    <span class="stat-value">32.1%</span>
                </div>
            </div>
            '''
        )}
        
        {render_dashboard_card(
            title='Recent Activity',
            content='''
            <div class="activity-list">
                <div class="activity-item">
                    <span class="activity-badge">New User</span>
                    <span>Jane Smith registered</span>
                    <span class="activity-time">2 hours ago</span>
                </div>
                <div class="activity-item">
                    <span class="activity-badge">Purchase</span>
                    <span>New premium subscription</span>
                    <span class="activity-time">5 hours ago</span>
                </div>
                <div class="activity-item">
                    <span class="activity-badge">System</span>
                    <span>Database backup completed</span>
                    <span class="activity-time">Yesterday</span>
                </div>
            </div>
            '''
        )}
    </div>
    """

    return dashboard_layout(
        title="Dashboard",
        content=content,
        username=username,
        current_page="dashboard"
    )
