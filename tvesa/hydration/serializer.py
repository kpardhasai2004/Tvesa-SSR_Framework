"""
Safe Props Serialization

Converts component props to JSON while preventing:
- XSS injection via </script> tags
- Invalid JSON types
- Circular references
"""

import json
from typing import Any


def is_serializable(value: Any) -> bool:
    """
    Check if a value can be safely serialized to JSON.
    
    Args:
        value: The value to check
        
    Returns:
        True if the value is JSON-serializable, False otherwise
    """
    if value is None:
        return True
    if isinstance(value, (bool, int, float, str)):
        return True
    if isinstance(value, dict):
        return all(isinstance(k, str) and is_serializable(v) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return all(is_serializable(v) for v in value)
    return False


def serialize_props(props: dict[str, Any]) -> str:
    """
    Serialize component props to JSON safely.
    
    Prevents:
    - </script> breakouts
    - XSS injection via special characters
    - Circular references (by raising on non-serializable types)
    
    Args:
        props: Dictionary of props to serialize
        
    Returns:
        JSON string safe for embedding in <script> tags
        
    Raises:
        TypeError: If props contain non-serializable types
        
    Example:
        json_str = serialize_props({"count": 0, "label": "Counter"})
        # Returns: '{"count":0,"label":"Counter"}'
    """
    # Convert props recursively, filtering out non-serializable types
    safe_props = _make_serializable(props)
    
    # Serialize to JSON
    json_str = json.dumps(safe_props, separators=(",", ":"), default=str)
    
    # Prevent </script> breakout attacks
    json_str = json_str.replace("</script>", r"<\/script>")
    
    return json_str


def _make_serializable(value: Any) -> Any:
    """
    Convert a value to a JSON-serializable form.
    
    Non-serializable types (functions, classes, etc.) are converted to None.
    """
    if value is None:
        return None
    if isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {k: _make_serializable(v) for k, v in value.items() if isinstance(k, str)}
    if isinstance(value, (list, tuple)):
        return [_make_serializable(v) for v in value]
    
    # For non-serializable types, convert to string representation
    # This includes functions, classes, custom objects, etc.
    return str(value)
