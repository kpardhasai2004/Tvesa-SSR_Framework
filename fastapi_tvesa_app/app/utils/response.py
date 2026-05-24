"""Response utilities for streaming and rendering."""
from typing import Any, AsyncIterator
from fastapi.responses import StreamingResponse
import json


async def stream_json_array(items: list[Any]) -> AsyncIterator[str]:
    """
    Stream a JSON array item by item.
    
    Args:
        items: List of items to stream
        
    Yields:
        JSON formatted strings
    """
    yield "[\n"
    for i, item in enumerate(items):
        if i > 0:
            yield ",\n"
        if isinstance(item, dict):
            yield json.dumps(item)
        else:
            yield json.dumps(item)
    yield "\n]"


async def stream_html_response(
    content: str,
    media_type: str = "text/html; charset=utf-8"
) -> StreamingResponse:
    """
    Create a streaming HTML response.
    
    Args:
        content: HTML content to stream
        media_type: Content type
        
    Returns:
        StreamingResponse
    """
    async def generate():
        yield content
    
    return StreamingResponse(generate(), media_type=media_type)


async def stream_chunks(
    content: str,
    chunk_size: int = 4096
) -> AsyncIterator[str]:
    """
    Stream content in chunks.
    
    Args:
        content: Content to stream
        chunk_size: Size of each chunk
        
    Yields:
        String chunks
    """
    for i in range(0, len(content), chunk_size):
        yield content[i : i + chunk_size]
