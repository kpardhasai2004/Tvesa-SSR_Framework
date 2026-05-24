"""Button component - Tvesa implementation."""
from typing import Optional, Any
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode


class Button(BaseComponent):
    """Button component for forms and actions."""

    hydrate = True

    def render(self) -> ElementNode:
        """Render button as Tvesa component."""
        label = self.get_prop("label", "Click me")
        button_type = self.get_prop("type", "button")
        variant = self.get_prop("variant", "primary")
        disabled = self.get_prop("disabled", False)
        onclick = self.get_prop("onclick")
        classes = self.get_prop("classes", "")

        all_classes = self.get_classes(
            "btn",
            f"btn-{variant}",
            classes,
        )

        attrs = {
            "class": all_classes,
            "type": button_type,
        }

        if onclick:
            attrs["onclick"] = onclick

        if disabled:
            attrs["disabled"] = "disabled"

        return ElementNode(
            "button",
            attributes=attrs,
            children=[TextNode(str(label))],
        )
