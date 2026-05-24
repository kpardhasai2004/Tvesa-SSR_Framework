import html

def escape_html(value):
    """
    Escape HTML to prevent XSS attacks.
    """
    return html.escape(value, quote=True)

def safe_html(value):
    """
    Mark a string as safe HTML.
    """
    class SafeString(str):
        pass

    return SafeString(value)
