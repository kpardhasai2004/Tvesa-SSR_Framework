from __future__ import annotations

from typing import List

from tvesa.core.node import ElementNode, Fragment, Node, TextNode
from tvesa.html.escape import escape_html
import asyncio


VOID_ELEMENTS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


class Renderer:
    """
    Converts a Node tree into an HTML string.
    """

    def render(self, node: Node) -> str:
        return self._render_node(node)

    def _render_node(self, node: Node) -> str:
        if isinstance(node, TextNode):
            return escape_html(node.text)

        if isinstance(node, Fragment):
            return "".join(self._render_node(child) for child in node.children)

        if isinstance(node, ElementNode):
            return self._render_element(node)

        raise TypeError(f"Unsupported node type: {type(node)}")

    def _render_element(self, node: ElementNode) -> str:
        tag = node.tag
        attrs = self._render_attributes(node.attributes)

        if tag in VOID_ELEMENTS:
            return f"<{tag}{attrs}>"

        children_html = "".join(
            self._render_node(child) for child in node.children
        )

        return f"<{tag}{attrs}>{children_html}</{tag}>"

    def _render_attributes(self, attributes: dict) -> str:
        if not attributes:
            return ""

        parts: List[str] = []

        for key, value in attributes.items():
            if value is True:
                parts.append(f"{key}")
            elif value is False or value is None:
                continue
            else:
                escaped = escape_html(str(value))
                parts.append(f'{key}="{escaped}"')

        return " " + " ".join(parts)


class AsyncRenderer:
    """
    Async server-side renderer for Tvesa components.
    """

    async def render(self, component):
        """
        Render a component asynchronously.
        """
        if asyncio.iscoroutinefunction(component.render):
            return await component.render()
        return component.render()


class OptimizedRenderer(Renderer):
    """
    Optimized renderer with caching and efficient node traversal.
    """

    def render(self, node: Node) -> str:
        cache_key = self._generate_cache_key(node)
        cached_result = self._get_from_cache(cache_key)
        if cached_result:
            return cached_result

        result = super().render(node)
        self._store_in_cache(cache_key, result)
        return result

    def _generate_cache_key(self, node: Node) -> str:
        return hash(node)

    def _get_from_cache(self, key: str) -> str:
        # Placeholder for cache retrieval logic
        return None

    def _store_in_cache(self, key: str, value: str) -> None:
        # Placeholder for cache storage logic
        pass


# Module-level convenience functions
_default_renderer = Renderer()


def render(node: Node) -> str:
    """
    Render a node tree to HTML string.
    
    Args:
        node: The node tree to render
        
    Returns:
        HTML string representation
    """
    return _default_renderer.render(node)


async def render_async(component) -> str:
    """
    Render a component asynchronously.
    
    Args:
        component: The component to render
        
    Returns:
        HTML string representation
    """
    renderer = AsyncRenderer()
    return await renderer.render(component)
