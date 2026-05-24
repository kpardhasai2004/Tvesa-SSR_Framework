"""Analytics page."""
from app.layouts.dashboard_layout import (
    dashboard_layout,
    render_dashboard_card
)


def render_analytics_page(username: str = "User") -> str:
    """
    Render analytics page with dummy data.

    Args:
        username: Current user's username

    Returns:
        HTML string
    """
    # Key metrics content
    key_metrics = render_dashboard_card(
        title='Total Page Views',
        content='<div style="font-size: 2.5em; color: #4f46e5; margin: 20px 0;">45,231</div><p style="color: #666; margin: 0;">+12% from last month</p>'
    )
    
    key_metrics += render_dashboard_card(
        title='Avg. Session Duration',
        content='<div style="font-size: 2.5em; color: #4f46e5; margin: 20px 0;">5m 42s</div><p style="color: #666; margin: 0;">+3% from last month</p>'
    )
    
    key_metrics += render_dashboard_card(
        title='Bounce Rate',
        content='<div style="font-size: 2.5em; color: #ef4444; margin: 20px 0;">32.1%</div><p style="color: #666; margin: 0;">-2.5% from last month</p>'
    )
    
    key_metrics += render_dashboard_card(
        title='Conversion Rate',
        content='<div style="font-size: 2.5em; color: #10b981; margin: 20px 0;">7.48%</div><p style="color: #666; margin: 0;">+1.2% from last month</p>'
    )

    # Device distribution
    device_content = '<div style="padding: 20px;">'
    device_content += '<div style="margin-bottom: 15px;"><p style="margin: 0 0 5px 0;"><strong>Desktop</strong> 65%</p><div style="background: #e5e7eb; height: 8px; border-radius: 4px;"><div style="background: #4f46e5; height: 100%; width: 65%; border-radius: 4px;"></div></div></div>'
    device_content += '<div style="margin-bottom: 15px;"><p style="margin: 0 0 5px 0;"><strong>Mobile</strong> 28%</p><div style="background: #e5e7eb; height: 8px; border-radius: 4px;"><div style="background: #8b5cf6; height: 100%; width: 28%; border-radius: 4px;"></div></div></div>'
    device_content += '<div><p style="margin: 0 0 5px 0;"><strong>Tablet</strong> 7%</p><div style="background: #e5e7eb; height: 8px; border-radius: 4px;"><div style="background: #06b6d4; height: 100%; width: 7%; border-radius: 4px;"></div></div></div>'
    device_content += '</div>'
    
    device_card = render_dashboard_card(
        title='Device Distribution',
        content=device_content
    )

    # Top pages
    pages_content = '<div style="padding: 20px;">'
    pages_content += '<div style="border-bottom: 1px solid #e5e7eb; padding-bottom: 12px; margin-bottom: 12px;"><div style="display: flex; justify-content: space-between;"><span><strong>/dashboard</strong></span><span style="color: #666;">12,542 views</span></div></div>'
    pages_content += '<div style="border-bottom: 1px solid #e5e7eb; padding-bottom: 12px; margin-bottom: 12px;"><div style="display: flex; justify-content: space-between;"><span><strong>/analytics</strong></span><span style="color: #666;">8,231 views</span></div></div>'
    pages_content += '<div style="border-bottom: 1px solid #e5e7eb; padding-bottom: 12px; margin-bottom: 12px;"><div style="display: flex; justify-content: space-between;"><span><strong>/profile</strong></span><span style="color: #666;">5,124 views</span></div></div>'
    pages_content += '<div style="padding-bottom: 12px;"><div style="display: flex; justify-content: space-between;"><span><strong>/settings</strong></span><span style="color: #666;">3,456 views</span></div></div>'
    pages_content += '</div>'
    
    pages_card = render_dashboard_card(
        title='Most Visited Pages',
        content=pages_content
    )

    content = f"""
    <div class="analytics-section">
        <h2>Key Metrics</h2>
        <div class="analytics-row">
            {key_metrics}
        </div>
    </div>

    <div class="analytics-section">
        <h2>Traffic by Device</h2>
        {device_card}
    </div>

    <div class="analytics-section">
        <h2>Top Pages</h2>
        {pages_card}
    </div>
    """

    return dashboard_layout(
        title="Analytics",
        content=content,
        username=username,
        current_page="analytics"
    )
