"""Loader and skeleton components."""
from typing import Any
from html import escape


class Loader:
    """Loading skeleton component."""

    def __init__(
        self,
        type: str = "spinner",
        size: str = "md",
        message: str = "Loading...",
        classes: str = "",
        **attributes: Any
    ) -> None:
        """
        Initialize loader component.

        Args:
            type: Loader type (spinner, skeleton, pulse)
            size: Size (sm, md, lg)
            message: Loading message
            classes: Additional CSS classes
            **attributes: Additional HTML attributes
        """
        self.type = type
        self.size = size
        self.message = message
        self.classes = classes
        self.attributes = attributes

    def render(self) -> str:
        """Render loader as HTML string."""
        loader_classes = f"loader loader-{self.type} loader-{self.size} {self.classes}".strip()

        attrs = " ".join(
            f'{k}="{escape(str(v))}"'
            for k, v in self.attributes.items()
            if v is not None
        )

        if self.type == "spinner":
            html = (
                f'<div class="{loader_classes}" {attrs}>'
                f'<div class="spinner"></div>'
                f'<p>{escape(self.message)}</p>'
                f'</div>'
            )
        elif self.type == "skeleton":
            html = (
                f'<div class="{loader_classes}" {attrs}>'
                f'<div class="skeleton-line"></div>'
                f'<div class="skeleton-line"></div>'
                f'<div class="skeleton-line" style="width: 60%"></div>'
                f'</div>'
            )
        elif self.type == "pulse":
            html = (
                f'<div class="{loader_classes}" {attrs}>'
                f'<div class="pulse"></div>'
                f'<p>{escape(self.message)}</p>'
                f'</div>'
            )
        else:
            html = f'<div class="{loader_classes}" {attrs}>{escape(self.message)}</div>'

        return html

    def __str__(self) -> str:
        """Return HTML string representation."""
        return self.render()


class Skeleton:
    """Skeleton loader component."""

    def __init__(
        self,
        lines: int = 3,
        height: str = "16px",
        classes: str = "",
        **attributes: Any
    ) -> None:
        """
        Initialize skeleton component.

        Args:
            lines: Number of skeleton lines
            height: Height of each line
            classes: Additional CSS classes
            **attributes: Additional HTML attributes
        """
        self.lines = lines
        self.height = height
        self.classes = classes
        self.attributes = attributes

    def render(self) -> str:
        """Render skeleton as HTML string."""
        skeleton_classes = f"skeleton {self.classes}".strip()

        attrs = " ".join(
            f'{k}="{escape(str(v))}"'
            for k, v in self.attributes.items()
            if v is not None
        )

        html = f'<div class="{skeleton_classes}" {attrs}>'
        for i in range(self.lines):
            width = "100%" if i < self.lines - 1 else "60%"
            html += f'<div class="skeleton-line" style="height: {self.height}; width: {width};"></div>'
        html += '</div>'
        return html

    def __str__(self) -> str:
        """Return HTML string representation."""
        return self.render()
