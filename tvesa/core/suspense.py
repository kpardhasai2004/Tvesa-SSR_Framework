from __future__ import annotations

import uuid
from typing import Any, Optional

from tvesa.core.component import Component
from tvesa.core.node import Node


class Suspense(Component):
    """
    Suspense boundary component with timeout support.
    
    Props:
        fallback: Node to render while loading
        children: Node to render when ready
        timeout: Optional timeout in seconds before using fallback
    """

    def __init__(self, fallback: Any, children: Any, timeout: Optional[float] = None):
        super().__init__(fallback=fallback, children=children, timeout=timeout)

    def render(self):
        return SuspenseBoundary(
            fallback=self.props["fallback"],
            children=self.props["children"],
            timeout=self.props.get("timeout"),
        )


class SuspenseBoundary(Node):
    """
    Internal suspense boundary marker.
    
    Supports:
    - Unique boundary ID
    - Fallback rendering
    - Timeout handling
    - Async task tracking
    
    Handled by AsyncStreamRenderer during streaming.
    """

    def __init__(self, fallback: Any, children: Any, timeout: Optional[float] = None):
        # SuspenseBoundary manages its own attributes
        super().__init__(children=None)

        # Unique boundary identifier for streaming markers
        self.boundary_id = f"s{uuid.uuid4().hex[:8]}"  # Short ID for HTML comments
        
        # Content
        self.fallback = fallback
        self.children = children
        
        # Timeout configuration
        self.timeout = timeout  # seconds
        self.timed_out = False
        
        # Task tracking
        self.task_id: Optional[str] = None
        self.task_result: Optional[str] = None

    def __repr__(self) -> str:
        return (
            f"SuspenseBoundary("
            f"id={self.boundary_id}, "
            f"timeout={self.timeout}, "
            f"fallback={self.fallback}, "
            f"children={self.children})"
        )


class SuspenseBoundary:
    """
    Suspense boundary for async components with fallback.
    """

    def __init__(self, fallback, children):
        self.fallback = fallback
        self.children = children

    async def render(self):
        try:
            return await self.children.render()
        except Exception:
            return self.fallback

