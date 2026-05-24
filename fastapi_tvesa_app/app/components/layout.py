"""Main layout wrapper component - Tvesa implementation."""
from typing import Optional, List, Dict, Any
from app.components.base import BaseComponent
from app.components.navbar import Header
from tvesa.core.node import ElementNode, TextNode, Node, Fragment


class Layout(BaseComponent):
    """Main layout wrapper component."""

    def render(self) -> ElementNode:
        """Render layout wrapper."""
        title = self.get_prop("title", "Tvesa Dashboard")
        content = self.get_prop("content")
        navbar = self.get_prop("navbar")
        footer = self.get_prop("footer", True)
        user = self.get_prop("user")
        extra_head = self.get_prop("extra_head", [])
        classes = self.get_prop("classes", "")

        children: List[Node] = []

        # Navbar
        if navbar:
            if isinstance(navbar, dict):
                children.append(Header(**navbar)())
            else:
                children.append(navbar)

        # Main content
        main_children: List[Node] = []

        if content:
            if isinstance(content, list):
                main_children.extend(content)
            else:
                main_children.append(content)

        if main_children:
            children.append(
                ElementNode(
                    "main",
                    attributes={"class": "main-content"},
                    children=main_children,
                )
            )

        # Footer
        if footer:
            children.append(
                ElementNode(
                    "footer",
                    attributes={"class": "main-footer"},
                    children=[
                        ElementNode(
                            "p",
                            children=[
                                TextNode("© 2024 Tvesa Dashboard. All rights reserved.")
                            ],
                        )
                    ],
                )
            )

        all_classes = self.get_classes("layout", classes)

        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=children,
        )


class PageLayout(BaseComponent):
    """Page layout with full HTML structure."""

    def render(self) -> ElementNode:
        """Render full page HTML."""
        title = self.get_prop("title", "Tvesa Dashboard")
        content = self.get_prop("content")
        navbar = self.get_prop("navbar")
        user = self.get_prop("user")
        extra_head = self.get_prop("extra_head", [])

        # Build head children
        head_children: List[Node] = [
            ElementNode("meta", attributes={"charset": "utf-8"}),
            ElementNode(
                "meta",
                attributes={
                    "name": "viewport",
                    "content": "width=device-width, initial-scale=1",
                },
            ),
            ElementNode(
                "title",
                children=[TextNode(title)],
            ),
            # Bootstrap CSS
            ElementNode(
                "link",
                attributes={
                    "rel": "stylesheet",
                    "href": "https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css",
                },
            ),
            # Custom CSS
            ElementNode(
                "link",
                attributes={
                    "rel": "stylesheet",
                    "href": "/static/css/style.css",
                },
            ),
        ]

        # Add extra head elements
        if extra_head:
            if isinstance(extra_head, list):
                head_children.extend(extra_head)
            else:
                head_children.append(extra_head)

        # Build body children
        body_children: List[Node] = []

        # Navbar
        if navbar:
            if isinstance(navbar, dict):
                body_children.append(Header(**navbar)())
            else:
                body_children.append(navbar)

        # Main content
        if content:
            if isinstance(content, list):
                body_children.extend(content)
            else:
                body_children.append(content)

        # Footer
        body_children.append(
            ElementNode(
                "footer",
                attributes={"class": "main-footer"},
                children=[
                    ElementNode(
                        "div",
                        attributes={"class": "footer-content"},
                        children=[
                            TextNode("© 2024 Tvesa Dashboard. All rights reserved.")
                        ],
                    )
                ],
            )
        )

        # Scripts
        body_children.extend([
            ElementNode(
                "script",
                attributes={
                    "src": "https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js",
                },
            ),
            ElementNode(
                "script",
                attributes={"src": "/static/js/app.js"},
            ),
        ])

        return ElementNode(
            "html",
            attributes={"lang": "en"},
            children=[
                ElementNode("head", children=head_children),
                ElementNode("body", children=body_children),
            ],
        )
