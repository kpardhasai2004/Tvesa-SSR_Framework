"""Card component - Tvesa implementation."""
from typing import Optional, List, Any
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode, Node


class Card(BaseComponent):
    """Card component with header, body, and footer."""

    def render(self) -> ElementNode:
        """Render card as Tvesa component."""
        title = self.get_prop("title")
        content = self.get_prop("content", [])
        footer = self.get_prop("footer")
        classes = self.get_prop("classes", "")

        children: List[Node] = []

        # Header with title
        if title:
            children.append(
                ElementNode(
                    "div",
                    attributes={"class": "card-header"},
                    children=[
                        ElementNode(
                            "h3",
                            attributes={"class": "card-title"},
                            children=[TextNode(str(title))],
                        )
                    ],
                )
            )

        # Body with content
        if content:
            body_children = content if isinstance(content, list) else [content]
            children.append(
                ElementNode(
                    "div",
                    attributes={"class": "card-body"},
                    children=body_children,
                )
            )

        # Footer
        if footer:
            footer_children = footer if isinstance(footer, list) else [footer]
            children.append(
                ElementNode(
                    "div",
                    attributes={"class": "card-footer"},
                    children=footer_children,
                )
            )

        all_classes = self.get_classes("card", classes)

        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=children,
        )


class DashboardCard(BaseComponent):
    """Dashboard metric card component."""

    def render(self) -> ElementNode:
        """Render dashboard card."""
        title = self.get_prop("title", "Metric")
        value = self.get_prop("value", "0")
        change = self.get_prop("change")
        change_type = self.get_prop("change_type", "neutral")  # positive, negative, neutral
        icon = self.get_prop("icon")
        classes = self.get_prop("classes", "")

        children: List[Node] = []

        # Icon if provided
        if icon:
            children.append(
                ElementNode(
                    "div",
                    attributes={"class": "dashboard-card-icon"},
                    children=[icon] if isinstance(icon, Node) else [TextNode(str(icon))],
                )
            )

        # Content
        content_children = [
            ElementNode(
                "div",
                attributes={"class": "dashboard-card-title"},
                children=[TextNode(str(title))],
            ),
            ElementNode(
                "div",
                attributes={"class": "dashboard-card-value"},
                children=[TextNode(str(value))],
            ),
        ]

        if change:
            change_class = f"dashboard-card-change change-{change_type}"
            change_text = f"{change:+.1f}%" if isinstance(change, (int, float)) else str(change)
            content_children.append(
                ElementNode(
                    "div",
                    attributes={"class": change_class},
                    children=[TextNode(change_text)],
                )
            )

        children.append(
            ElementNode(
                "div",
                attributes={"class": "dashboard-card-content"},
                children=content_children,
            )
        )

        all_classes = self.get_classes("dashboard-card", classes)

        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=children,
        )
