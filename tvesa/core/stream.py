import asyncio


# Core streaming logic
class StreamRenderer:
    """
    Streaming renderer for progressive HTML rendering.
    """

    async def stream(self, component):
        """
        Stream HTML chunks as they are rendered.
        """
        yield "<html>"
        yield await component.render()
        yield "</html>"


# Module-level convenience function
_default_stream_renderer = StreamRenderer()


async def stream(component):
    """
    Stream HTML chunks from a component asynchronously.
    
    Args:
        component: The component to stream
        
    Yields:
        HTML string chunks
    """
    async for chunk in _default_stream_renderer.stream(component):
        yield chunk
