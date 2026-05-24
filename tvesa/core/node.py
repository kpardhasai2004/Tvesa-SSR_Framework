from __future__ import annotations

from typing import Any, Iterable, List, Union


# =====================================================
# Renderer Configuration (Embedded)
# =====================================================

class RendererConfig:
    """
    Global renderer configuration.

    You can adjust these safely without modifying renderer logic.
    """

    # Enable detailed debug output in renderer
    DEBUG: bool = False

    # Prevent infinite recursion loops
    MAX_RENDER_DEPTH: int = 100


# =====================================================
# Type Definitions
# =====================================================

Child = Union["Node", str, int, float, None]


# =====================================================
# Base Node
# =====================================================

class Node:
    """
    Base node class.

    Represents a renderable unit in the Tvesa tree.
    """

    def __init__(self, children: Iterable[Child] | None = None) -> None:
        self.children: List[Node] = []

        # Used internally by renderer to detect recursion
        self._render_marker: int | None = None

        if children:
            self._add_children(children)

    # -----------------------------------
    # Child Normalization
    # -----------------------------------

    def _add_children(self, children: Iterable[Child]) -> None:
        for child in children:
            normalized = self._normalize_child(child)
            if normalized is not None:
                self.children.append(normalized)

    def _normalize_child(self, child: Child) -> Node | None:
        from tvesa.core.component import Component
        import inspect

        if child is None:
            return None

        if isinstance(child, Node):
            return child

        # Convert primitives to TextNode
        if isinstance(child, (str, int, float)):
            return TextNode(str(child))

        # Allow Components directly in tree
        if isinstance(child, Component):
            return child

        # Prevent accidental async leakage
        if inspect.isawaitable(child):
            raise TypeError(
                "Awaitable detected in children. "
                "Async components must be returned from render(), "
                "not placed directly in children."
            )

        raise TypeError(f"Invalid child type: {type(child)}")

    # -----------------------------------
    # Debug
    # -----------------------------------

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(children={self.children})"


# =====================================================
# Text Node
# =====================================================

class TextNode(Node):
    """
    Represents raw text inside the render tree.
    """

    def __init__(self, text: str) -> None:
        self.text = text
        super().__init__(children=None)

    def __repr__(self) -> str:
        return f"TextNode({self.text!r})"


# =====================================================
# Element Node
# =====================================================

class ElementNode(Node):
    """
    Represents an HTML element node.
    """

    def __init__(
        self,
        tag: str,
        *,
        attributes: dict[str, Any] | None = None,
        children: Iterable[Child] | None = None,
    ) -> None:
        self.tag = tag
        self.attributes = attributes or {}
        super().__init__(children)

    def __repr__(self) -> str:
        return (
            f"ElementNode(tag={self.tag!r}, "
            f"attributes={self.attributes!r}, "
            f"children={self.children!r})"
        )


# =====================================================
# Fragment Node
# =====================================================

class Fragment(Node):
    """
    Represents a group of children without a wrapping tag.
    """

    def __repr__(self) -> str:
        return f"Fragment(children={self.children})"
