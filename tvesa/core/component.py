from __future__ import annotations

from typing import Any, Dict
import inspect
import hashlib
import json

from tvesa.core.node import Node
from tvesa.core.cache import get_cache
from tvesa.core.context import get_current_context


class Component:
    """
    Base class for all Tvesa components.

    A component receives props and returns a Node tree.
    """

    # -----------------------------------
    # Configurable Flags
    # -----------------------------------
    cache_enabled: bool = False
    cache_ttl: int | None = None
    assets: dict | None = None
    hydrate: bool = False

    def __init__(self, **props: Any) -> None:
        self.props: Dict[str, Any] = props or {}

    # -----------------------------------
    # Must Be Implemented
    # -----------------------------------
    def render(self) -> Node:
        """
        Must return a Node tree (or awaitable Node).
        """
        raise NotImplementedError(
            f"{self.__class__.__name__} must implement render()"
        )

    # -----------------------------------
    # Component Execution
    # -----------------------------------
    def __call__(self) -> Any:
        """
        Executes the component with optional caching.

        IMPORTANT:
        - Does NOT swallow exceptions.
        - Returns Node or awaitable Node.
        - Async resolution handled here.
        - ErrorBoundary handled by renderer.
        """

        cache = get_cache() if self.cache_enabled else None
        key = self.cache_key() if cache else None

        # -----------------------------------
        # Cache Hit
        # -----------------------------------
        if cache and key:
            cached = cache.get(key)
            if cached is not None:
                return cached

        # -----------------------------------
        # Execute render()
        # -----------------------------------
        result = self.render()

        # -----------------------------------
        # Async Component
        # -----------------------------------
        if inspect.isawaitable(result):

            async def _async_wrapper():
                resolved = await result

                if not isinstance(resolved, Node):
                    raise TypeError(
                        f"{self.__class__.__name__}.render() "
                        f"must return a Node, got {type(resolved)}"
                    )

                if cache and key:
                    cache.set(key, resolved, ttl=self.cache_ttl)

                return resolved

            return _async_wrapper()

        # -----------------------------------
        # Sync Component
        # -----------------------------------
        if not isinstance(result, Node):
            raise TypeError(
                f"{self.__class__.__name__}.render() "
                f"must return a Node, got {type(result)}"
            )

        if cache and key:
            cache.set(key, result, ttl=self.cache_ttl)

        return result

    # -----------------------------------
    # Asset Registration
    # -----------------------------------
    def _register_assets(self, registry):
        """
        Register component assets with the renderer's asset registry.
        
        Called during rendering to collect all component assets.
        """
        if not self.assets:
            return
        
        # Register CSS files
        for css_path in self.assets.get("css", []):
            if css_path:
                registry.add_css(css_path)
        
        # Register JS files
        for js_path in self.assets.get("js", []):
            if js_path:
                registry.add_js(js_path)
        
        # Register inline styles
        for inline_css in self.assets.get("inline", []):
            if inline_css:
                registry.add_inline_style(inline_css)

    # -----------------------------------
    # Cache Key Generation
    # -----------------------------------
    def cache_key(self) -> str:
        """
        Generates a unique cache key based on:
        - Component name
        - Props
        - Current context
        """

        ctx_dict = {}

        try:
            ctx = get_current_context()
            ctx_dict = ctx.all()
        except RuntimeError:
            pass

        base = {
            "component": self.__class__.__name__,
            "props": self.props,
            "context": ctx_dict,
        }

        raw = json.dumps(base, sort_keys=True, default=str)
        return hashlib.sha256(raw.encode()).hexdigest()

    # -----------------------------------
    # Debug
    # -----------------------------------
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(props={self.props})"
