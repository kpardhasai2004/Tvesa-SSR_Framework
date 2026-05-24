# Tvesa/core/error.py

from __future__ import annotations
from typing import Any
import uuid

from tvesa.core.component import Component
from tvesa.core.node import Node


class ErrorBoundary(Component):
    """
    Public ErrorBoundary component.

    Usage:
        ErrorBoundary(fallback=..., children=...)
    """

    def __init__(self, fallback: Any, children: Any):
        super().__init__(fallback=fallback, children=children)

    def render(self) -> Node:
        return ErrorBoundaryNode(
            fallback=self.props["fallback"],
            children=self.props["children"],
        )


class ErrorBoundaryNode(Node):
    """
    Internal marker node handled by AsyncStreamRenderer.
    """

    def __init__(self, fallback: Any, children: Any):
        super().__init__(children=None)
        self.id = f"E {uuid.uuid4().hex[:8]}"
        self.fallback = fallback
        self.children = children  # NOT using Node.children intentionally

    def __repr__(self) -> str:
        return (
            f"ErrorBoundaryNode("
            f"id={self.id}, "
            f"fallback={self.fallback}, "
            f"children={self.children})"
        )


class ErrorBoundary:
    """
    Error boundary for catching rendering errors.
    """

    def __init__(self, fallback, children):
        self.fallback = fallback
        self.children = children

    async def render(self):
        try:
            return await self.children.render()
        except Exception:
            return self.fallback
