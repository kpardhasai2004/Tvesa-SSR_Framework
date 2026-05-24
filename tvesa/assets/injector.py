"""
Asset HTML Injector

Generates HTML tags for CSS and JS assets.
"""

from typing import List


def render_css_links(css_files: List[str]) -> str:
    """
    Generate HTML <link> tags for CSS files.
    
    Args:
        css_files: List of CSS file paths/URLs
        
    Returns:
        HTML string with <link rel="stylesheet"> tags
    """
    if not css_files:
        return ""
    
    lines = []
    for href in sorted(css_files):
        if href:
            lines.append(f'<link rel="stylesheet" href="{href}">')
    
    return "\n".join(lines)


def render_js_scripts(js_files: List[str]) -> str:
    """
    Generate HTML <script> tags for JS files.
    
    Args:
        js_files: List of JS file paths/URLs
        
    Returns:
        HTML string with <script src="..."></script> tags
    """
    if not js_files:
        return ""
    
    lines = []
    for src in sorted(js_files):
        if src:
            lines.append(f'<script src="{src}" defer></script>')
    
    return "\n".join(lines)


def render_inline_styles(styles: List[str]) -> str:
    """
    Generate HTML <style> tags for inline CSS.
    
    Args:
        styles: List of CSS content strings
        
    Returns:
        HTML string with <style>...</style> tags
    """
    if not styles:
        return ""
    
    lines = []
    for css in sorted(styles):
        if css:
            lines.append(f"<style>{css}</style>")
    
    return "\n".join(lines)


def render_all_assets(css_files: List[str], js_files: List[str], 
                      inline_styles: List[str] = None) -> str:
    """
    Generate all HTML asset tags.
    
    Order:
    1. CSS links
    2. Inline styles  
    3. JS scripts
    
    Args:
        css_files: List of CSS file paths
        js_files: List of JS file paths
        inline_styles: Optional list of inline CSS
        
    Returns:
        Combined HTML for all assets
    """
    inline_styles = inline_styles or []
    parts = []
    
    # CSS links
    css_html = render_css_links(css_files)
    if css_html:
        parts.append(css_html)
    
    # Inline styles
    inline_html = render_inline_styles(inline_styles)
    if inline_html:
        parts.append(inline_html)
    
    # JS scripts
    js_html = render_js_scripts(js_files)
    if js_html:
        parts.append(js_html)
    
    return "\n".join(parts)
