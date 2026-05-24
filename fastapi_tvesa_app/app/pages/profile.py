"""User profile page."""
from app.layouts.dashboard_layout import (
    dashboard_layout,
    render_dashboard_card
)


def render_profile_page(username: str = "User", email: str = "user@example.com") -> str:
    """
    Render user profile page.

    Args:
        username: User's username
        email: User's email

    Returns:
        HTML string
    """
    content = f"""
    <div class="profile-container">
        {render_dashboard_card(
            title='Profile Information',
            content=f'''
            <div class="profile-form">
                <div class="profile-avatar">
                    <div class="avatar-placeholder">
                        <span>{username[0].upper()}</span>
                    </div>
                </div>
                
                <form class="form-section">
                    <div class="form-group">
                        <label>Full Name</label>
                        <input type="text" class="form-control" value="{username}" />
                    </div>
                    
                    <div class="form-group">
                        <label>Email Address</label>
                        <input type="email" class="form-control" value="{email}" readonly />
                    </div>
                    
                    <div class="form-group">
                        <label>Username</label>
                        <input type="text" class="form-control" value="{username}" />
                    </div>
                    
                    <div class="form-actions">
                        <button type="submit" class="btn btn-primary">Save Changes</button>
                        <button type="reset" class="btn btn-secondary">Cancel</button>
                    </div>
                </form>
            </div>
            ''',
            classes='profile-card'
        )}
        
        {render_dashboard_card(
            title='Change Password',
            content='''
            <form class="form-section">
                <div class="form-group">
                    <label>Current Password</label>
                    <input type="password" class="form-control" placeholder="Enter current password" />
                </div>
                
                <div class="form-group">
                    <label>New Password</label>
                    <input type="password" class="form-control" placeholder="Enter new password" />
                </div>
                
                <div class="form-group">
                    <label>Confirm New Password</label>
                    <input type="password" class="form-control" placeholder="Confirm new password" />
                </div>
                
                <div class="form-actions">
                    <button type="submit" class="btn btn-primary">Update Password</button>
                </div>
            </form>
            ''',
            classes='profile-card'
        )}
        
        {render_dashboard_card(
            title='Account Activity',
            content='''
            <div class="activity-log">
                <div class="activity-entry">
                    <span class="activity-time">Today at 10:30 AM</span>
                    <span class="activity-desc">Logged in from Chrome on Windows</span>
                </div>
                <div class="activity-entry">
                    <span class="activity-time">Yesterday at 2:15 PM</span>
                    <span class="activity-desc">Updated profile information</span>
                </div>
                <div class="activity-entry">
                    <span class="activity-time">2 days ago</span>
                    <span class="activity-desc">Logged in from Safari on macOS</span>
                </div>
                <div class="activity-entry">
                    <span class="activity-time">3 days ago</span>
                    <span class="activity-desc">Account created</span>
                </div>
            </div>
            ''',
            classes='profile-card'
        )}
    </div>
    """

    return dashboard_layout(
        title="Profile",
        content=content,
        username=username,
        current_page="profile"
    )
