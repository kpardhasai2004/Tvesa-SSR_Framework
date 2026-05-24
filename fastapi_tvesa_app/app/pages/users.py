"""Users page."""
from app.layouts.dashboard_layout import (
    dashboard_layout,
    render_dashboard_card
)


def render_users_page(username: str = "User") -> str:
    """
    Render users management page with dummy data.

    Args:
        username: Current user's username

    Returns:
        HTML string
    """
    content = f"""
    <div class="users-container">
        {render_dashboard_card(
            title='User Management',
            content='''
            <div style="padding: 20px;">
                <button class="btn btn-primary" style="margin-bottom: 20px;">+ Add New User</button>
                
                <table style="width: 100%; border-collapse: collapse;">
                    <thead>
                        <tr style="border-bottom: 2px solid #e5e7eb;">
                            <th style="text-align: left; padding: 12px; font-weight: 600;">Name</th>
                            <th style="text-align: left; padding: 12px; font-weight: 600;">Email</th>
                            <th style="text-align: left; padding: 12px; font-weight: 600;">Role</th>
                            <th style="text-align: left; padding: 12px; font-weight: 600;">Status</th>
                            <th style="text-align: left; padding: 12px; font-weight: 600;">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr style="border-bottom: 1px solid #e5e7eb;">
                            <td style="padding: 12px;">John Doe</td>
                            <td style="padding: 12px;">john@example.com</td>
                            <td style="padding: 12px;"><span style="background: #dbeafe; color: #1e40af; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Admin</span></td>
                            <td style="padding: 12px;"><span style="background: #dcfce7; color: #15803d; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Active</span></td>
                            <td style="padding: 12px;">
                                <button style="background: none; border: none; color: #4f46e5; cursor: pointer; margin-right: 10px;">Edit</button>
                                <button style="background: none; border: none; color: #ef4444; cursor: pointer;">Delete</button>
                            </td>
                        </tr>
                        <tr style="border-bottom: 1px solid #e5e7eb;">
                            <td style="padding: 12px;">Jane Smith</td>
                            <td style="padding: 12px;">jane@example.com</td>
                            <td style="padding: 12px;"><span style="background: #f3e8ff; color: #6d28d9; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Manager</span></td>
                            <td style="padding: 12px;"><span style="background: #dcfce7; color: #15803d; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Active</span></td>
                            <td style="padding: 12px;">
                                <button style="background: none; border: none; color: #4f46e5; cursor: pointer; margin-right: 10px;">Edit</button>
                                <button style="background: none; border: none; color: #ef4444; cursor: pointer;">Delete</button>
                            </td>
                        </tr>
                        <tr style="border-bottom: 1px solid #e5e7eb;">
                            <td style="padding: 12px;">Bob Johnson</td>
                            <td style="padding: 12px;">bob@example.com</td>
                            <td style="padding: 12px;"><span style="background: #fef3c7; color: #92400e; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">User</span></td>
                            <td style="padding: 12px;"><span style="background: #dcfce7; color: #15803d; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Active</span></td>
                            <td style="padding: 12px;">
                                <button style="background: none; border: none; color: #4f46e5; cursor: pointer; margin-right: 10px;">Edit</button>
                                <button style="background: none; border: none; color: #ef4444; cursor: pointer;">Delete</button>
                            </td>
                        </tr>
                        <tr style="border-bottom: 1px solid #e5e7eb;">
                            <td style="padding: 12px;">Alice Brown</td>
                            <td style="padding: 12px;">alice@example.com</td>
                            <td style="padding: 12px;"><span style="background: #fef3c7; color: #92400e; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">User</span></td>
                            <td style="padding: 12px;"><span style="background: #fee2e2; color: #991b1b; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Inactive</span></td>
                            <td style="padding: 12px;">
                                <button style="background: none; border: none; color: #4f46e5; cursor: pointer; margin-right: 10px;">Edit</button>
                                <button style="background: none; border: none; color: #ef4444; cursor: pointer;">Delete</button>
                            </td>
                        </tr>
                        <tr>
                            <td style="padding: 12px;">Charlie Davis</td>
                            <td style="padding: 12px;">charlie@example.com</td>
                            <td style="padding: 12px;"><span style="background: #fef3c7; color: #92400e; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">User</span></td>
                            <td style="padding: 12px;"><span style="background: #dcfce7; color: #15803d; padding: 4px 12px; border-radius: 12px; font-size: 0.85em;">Active</span></td>
                            <td style="padding: 12px;">
                                <button style="background: none; border: none; color: #4f46e5; cursor: pointer; margin-right: 10px;">Edit</button>
                                <button style="background: none; border: none; color: #ef4444; cursor: pointer;">Delete</button>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
            '''
        )}
    </div>

    <div class="users-stats">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-top: 20px;">
            {render_dashboard_card(
                title='Total Users',
                content='''
                <div class="metric-value" style="font-size: 2.5em; color: #4f46e5; margin: 20px 0;">
                    1,245
                </div>
                <p style="color: #666; margin: 0;">+45 this month</p>
                '''
            )}
            {render_dashboard_card(
                title='Active Users',
                content='''
                <div class="metric-value" style="font-size: 2.5em; color: #10b981; margin: 20px 0;">
                    1,128
                </div>
                <p style="color: #666; margin: 0;">90.6% of total</p>
                '''
            )}
            {render_dashboard_card(
                title='New This Week',
                content='''
                <div class="metric-value" style="font-size: 2.5em; color: #f59e0b; margin: 20px 0;">
                    12
                </div>
                <p style="color: #666; margin: 0;">↑ 3 from last week</p>
                '''
            )}
        </div>
    </div>
    """

    return dashboard_layout(
        title="Users",
        content=content,
        username=username,
        current_page="users"
    )
