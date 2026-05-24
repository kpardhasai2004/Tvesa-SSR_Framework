"""
Runtime Script Constants

Defines the location of the Tvesa runtime script.
"""

# Default runtime script location
RUNTIME_JS = "/Tvesa/runtime.js"

# Alternative CDN location (for production)
RUNTIME_JS_CDN = "https://cdn.jsdelivr.net/npm/Tvesa-runtime@1.0.0/dist/runtime.js"

# Local development path
RUNTIME_JS_LOCAL = "/static/Tvesa/runtime.js"


def get_runtime_script_tag(cdn: bool = False, local: bool = False) -> str:
    """
    Generate the <script> tag for the Tvesa runtime.
    
    Args:
        cdn: Use CDN version
        local: Use local development version
        
    Returns:
        HTML script tag for runtime
    """
    if cdn:
        src = RUNTIME_JS_CDN
    elif local:
        src = RUNTIME_JS_LOCAL
    else:
        src = RUNTIME_JS
    
    return f'<script src="{src}" defer></script>'
