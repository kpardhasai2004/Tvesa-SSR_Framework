"""Loading spinner component - Tvesa implementation."""
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode


class Spinner(BaseComponent):
    """Loading spinner component for async operations."""

    def render(self) -> ElementNode:
        """Render spinner as Tvesa component."""
        size = self.get_prop("size", "md")  # sm, md, lg
        text = self.get_prop("text", "Loading...")
        classes = self.get_prop("classes", "")

        all_classes = self.get_classes(
            "spinner",
            f"spinner-{size}",
            classes,
        )

        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "spinner-inner"},
                ),
                ElementNode(
                    "p",
                    attributes={"class": "spinner-text"},
                    children=[TextNode(text)],
                ),
            ],
        )
