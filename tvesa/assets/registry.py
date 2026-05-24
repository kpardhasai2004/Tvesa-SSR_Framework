from __future__ import annotations
from typing import Set, List


class AssetRegistry:
    """
    Per-request asset registry.

    Deduplicates:
    - CSS links
    - JS links
    - Inline styles

    Injected automatically into <head>.
    """

    def __init__(self) -> None:
        self._css_links: Set[str] = set()
        self._js_links: Set[str] = set()
        self._inline_styles: Set[str] = set()

        # Prevent multiple injections
        self._head_flushed: bool = False

    # -------------------------
    # Registration
    # -------------------------

    def add_css(self, href: str) -> None:
        if href:
            self._css_links.add(href)

    def add_js(self, src: str) -> None:
        if src:
            self._js_links.add(src)

    def add_inline_style(self, css: str) -> None:
        if css:
            self._inline_styles.add(css)

    # -------------------------
    # Render
    # -------------------------

    def render_head_assets(self) -> str:
        """
        Returns HTML for injection into <head>.
        This method can be called to get CSS/JS links.
        """
        parts: List[str] = []

        # CSS links (always go first)
        for href in sorted(self._css_links):
            parts.append(f'<link rel="stylesheet" href="{href}">')

        # Inline styles
        for style in sorted(self._inline_styles):
            parts.append(f"<style>{style}</style>")

        # JS links (go after CSS)
        for src in sorted(self._js_links):
            parts.append(f'<script src="{src}" defer></script>')

        return "\n".join(parts) if parts else ""

    def render_assets_inline(self) -> str:
        """
        Same as render_head_assets but doesn't set flush flag.
        Used for injecting assets inline in the document.
        """
        return self.render_head_assets()

    # -------------------------
    # Debug
    # -------------------------

    def snapshot(self) -> dict:
        return {
            "css": list(self._css_links),
            "js": list(self._js_links),
            "inline_styles": list(self._inline_styles),
        }
