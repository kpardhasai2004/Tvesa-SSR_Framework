"""Badge component."""
from typing import Any, Optional
from html import escape


class Badge:
    """Badge component for labels and tags."""

    def __init__(
        self,
        text: str,
        variant: str = "primary",
        classes: str = "",
        **attributes: Any
    ) -> None:
        """
        Initialize badge component.

        Args:
            text: Badge text
            variant: Badge variant (primary, success, warning, danger, info)
            classes: Additional CSS classes
            **attributes: Additional HTML attributes
        """
        self.text = text
        self.variant = variant
        self.classes = classes
        self.attributes = attributes

    def render(self) -> str:
        """Render badge as HTML string."""
        variant_class = f"badge-{self.variant}"
        all_classes = f"badge {variant_class} {self.classes}".strip()

        attrs = " ".join(
            f'{k}="{escape(str(v))}"'
            for k, v in self.attributes.items()
            if v is not None
        )

        return f'<span class="{all_classes}" {attrs}>{escape(self.text)}</span>'

    def __str__(self) -> str:
        """Return HTML string representation."""
        return self.render()


class BadgeGroup:
    """Group of badges."""

    def __init__(self, badges: list[Badge], classes: str = "") -> None:
        """
        Initialize badge group.

        Args:
            badges: List of Badge objects
            classes: Additional CSS classes
        """
        self.badges = badges
        self.classes = classes

    def render(self) -> str:
        """Render badge group as HTML string."""
        all_classes = f"badge-group {self.classes}".strip()
        html = f'<div class="{all_classes}">'
        for badge in self.badges:
            html += badge.render()
        html += '</div>'
        return html

    def __str__(self) -> str:
        """Return HTML string representation."""
        return self.render()
