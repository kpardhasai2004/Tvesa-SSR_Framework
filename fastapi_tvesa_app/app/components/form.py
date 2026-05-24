"""Form component - Tvesa implementation."""
from typing import Optional, List, Dict, Any
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode, Node


class FormField(BaseComponent):
    """Individual form field component."""

    def render(self) -> ElementNode:
        """Render form field."""
        label = self.get_prop("label")
        name = self.get_prop("name")
        field_type = self.get_prop("type", "text")
        placeholder = self.get_prop("placeholder", "")
        required = self.get_prop("required", False)
        value = self.get_prop("value", "")
        error = self.get_prop("error")
        classes = self.get_prop("classes", "")

        children: List[Node] = []

        # Label
        if label:
            label_children = [TextNode(label)]
            if required:
                label_children.append(
                    ElementNode(
                        "span",
                        attributes={"class": "required-indicator"},
                        children=[TextNode(" *")],
                    )
                )

            children.append(
                ElementNode(
                    "label",
                    attributes={"class": "form-label", "for": name},
                    children=label_children,
                )
            )

        # Input field
        input_attrs = {
            "type": field_type,
            "name": name,
            "id": name,
            "class": "form-control",
        }

        if placeholder:
            input_attrs["placeholder"] = placeholder
        if required:
            input_attrs["required"] = "required"
        if value:
            input_attrs["value"] = str(value)

        children.append(ElementNode("input", attributes=input_attrs))

        # Error message
        if error:
            children.append(
                ElementNode(
                    "div",
                    attributes={"class": "form-error"},
                    children=[TextNode(str(error))],
                )
            )

        all_classes = self.get_classes("form-group", classes)

        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=children,
        )


class Form(BaseComponent):
    """Form component with fields."""

    def render(self) -> ElementNode:
        """Render form as Tvesa component."""
        method = self.get_prop("method", "POST")
        action = self.get_prop("action", "#")
        fields = self.get_prop("fields", [])
        submit_label = self.get_prop("submit_label", "Submit")
        classes = self.get_prop("classes", "")

        children: List[Node] = []

        # Form fields
        for field in fields:
            if isinstance(field, dict):
                children.append(FormField(**field)())
            else:
                children.append(field)

        # Submit button
        children.append(
            ElementNode(
                "button",
                attributes={
                    "type": "submit",
                    "class": "btn btn-primary",
                },
                children=[TextNode(submit_label)],
            )
        )

        all_classes = self.get_classes("form", classes)

        return ElementNode(
            "form",
            attributes={
                "class": all_classes,
                "method": method,
                "action": action,
            },
            children=children,
        )
