"""Base component utilities and common helpers."""
from typing import Any, Dict, Optional, List
from tvesa.core.component import Component
from tvesa.core.node import ElementNode, TextNode, Fragment


class BaseComponent(Component):
    """Extended base component with common utilities."""

    def get_prop(self, key: str, default: Any = None) -> Any:
        """Get a prop with a default value."""
        return self.props.get(key, default)

    def get_classes(self, *class_list: str, **conditional_classes: bool) -> str:
        """Build a class string from positional and conditional classes."""
        classes = list(class_list)
        for cls, condition in conditional_classes.items():
            if condition:
                classes.append(cls)
        return " ".join(filter(None, classes))

    def create_element(
        self,
        tag: str,
        attrs: Optional[Dict[str, Any]] = None,
        children: Optional[List] = None,
    ) -> ElementNode:
        """Create an ElementNode with convenience defaults."""
        return ElementNode(tag, attributes=attrs or {}, children=children or [])

    def create_text(self, text: str) -> TextNode:
        """Create a TextNode."""
        return TextNode(str(text))

    def create_fragment(self, children: Optional[List] = None) -> Fragment:
        """Create a Fragment node."""
        return Fragment(children=children or [])


class PageComponent(BaseComponent):
    """Base class for page components with common patterns."""

    cache_enabled = False

    async def load_data(self) -> Dict[str, Any]:
        """Override to load async data. Return dict of data."""
        return {}

    def render(self):
        """Render method that handles data loading."""
        return self._render_with_data()

    def _render_with_data(self):
        """Override in subclass. Called with data already loaded."""
        raise NotImplementedError(f"{self.__class__.__name__} must implement _render_with_data()")


def create_button(
    label: str,
    variant: str = "primary",
    onclick: Optional[str] = None,
    disabled: bool = False,
    classes: str = "",
    **attrs: Any
) -> ElementNode:
    """Helper to create a button element."""
    all_classes = f"btn btn-{variant} {classes}".strip()
    attributes = {"class": all_classes, "type": "button"}

    if onclick:
        attributes["onclick"] = onclick
    if disabled:
        attributes["disabled"] = "disabled"

    attributes.update(attrs)

    return ElementNode("button", attributes=attributes, children=[TextNode(label)])


def create_link(
    href: str, label: str, classes: str = "", **attrs: Any
) -> ElementNode:
    """Helper to create a link element."""
    all_classes = f"{classes}".strip()
    attributes = {"href": href}
    if all_classes:
        attributes["class"] = all_classes
    attributes.update(attrs)

    return ElementNode("a", attributes=attributes, children=[TextNode(label)])


def create_card(
    title: Optional[str] = None,
    content: Optional[List] = None,
    footer: Optional[List] = None,
    classes: str = "",
) -> ElementNode:
    """Helper to create a card element."""
    children = []

    if title:
        children.append(
            ElementNode(
                "div",
                attributes={"class": "card-header"},
                children=[ElementNode("h3", children=[TextNode(title)])],
            )
        )

    if content:
        children.append(
            ElementNode(
                "div",
                attributes={"class": "card-body"},
                children=content,
            )
        )

    if footer:
        children.append(
            ElementNode(
                "div",
                attributes={"class": "card-footer"},
                children=footer,
            )
        )

    all_classes = f"card {classes}".strip()
    return ElementNode("div", attributes={"class": all_classes}, children=children)
