"""Settings page."""
from app.layouts.dashboard_layout import (
    dashboard_layout,
    render_dashboard_card
)


def render_settings_page(username: str = "User") -> str:
    """
    Render settings page.

    Args:
        username: Current user's username

    Returns:
        HTML string
    """
    content = f"""
    <div class="settings-container">
        {render_dashboard_card(
            title='General Settings',
            content='''
            <form class="form-section">
                <div class="form-group">
                    <label>
                        <input type="checkbox" checked />
                        <span>Email Notifications</span>
                    </label>
                    <p class="form-help">Receive emails about important updates</p>
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" checked />
                        <span>Product Updates</span>
                    </label>
                    <p class="form-help">Get notified about new features and updates</p>
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" />
                        <span>Weekly Digest</span>
                    </label>
                    <p class="form-help">Receive weekly summary of your analytics</p>
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" checked />
                        <span>Security Alerts</span>
                    </label>
                    <p class="form-help">Get alerts for security-related activities</p>
                </div>
                
                <div class="form-actions">
                    <button type="submit" class="btn btn-primary">Save Settings</button>
                </div>
            </form>
            ''',
            classes='settings-card'
        )}
        
        {render_dashboard_card(
            title='Privacy & Security',
            content='''
            <form class="form-section">
                <div class="form-group">
                    <label>Data Privacy Level</label>
                    <select class="form-control">
                        <option>Standard</option>
                        <option selected>Enhanced</option>
                        <option>Maximum</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label>Session Timeout (minutes)</label>
                    <input type="number" class="form-control" value="30" />
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" checked />
                        <span>Two-Factor Authentication</span>
                    </label>
                    <p class="form-help">Require 2FA for account access</p>
                </div>
                
                <div class="form-actions">
                    <button type="submit" class="btn btn-primary">Update Security Settings</button>
                </div>
            </form>
            ''',
            classes='settings-card'
        )}
        
        {render_dashboard_card(
            title='Connected Integrations',
            content='''
            <div class="integrations-list">
                <div class="integration-item">
                    <div class="integration-info">
                        <h4>Google Analytics</h4>
                        <p>Last synced 2 hours ago</p>
                    </div>
                    <button class="btn btn-sm btn-secondary">Reconnect</button>
                </div>
                
                <div class="integration-item">
                    <div class="integration-info">
                        <h4>Slack</h4>
                        <p>Not connected</p>
                    </div>
                    <button class="btn btn-sm btn-primary">Connect</button>
                </div>
                
                <div class="integration-item">
                    <div class="integration-info">
                        <h4>GitHub</h4>
                        <p>Connected since Jan 15, 2024</p>
                    </div>
                    <button class="btn btn-sm btn-danger">Disconnect</button>
                </div>
            </div>
            ''',
            classes='settings-card'
        )}
        
        {render_dashboard_card(
            title='Danger Zone',
            content='''
            <div class="danger-section">
                <div class="danger-item">
                    <div class="danger-info">
                        <h4>Delete Account</h4>
                        <p>Permanently delete your account and all associated data</p>
                    </div>
                    <button class="btn btn-danger">Delete Account</button>
                </div>
            </div>
            ''',
            classes='settings-card danger-card'
        )}
    </div>
    """

    return dashboard_layout(
        title="Settings",
        content=content,
        username=username,
        current_page="settings"
    )
