"""Navigation bar component - Tvesa implementation."""
from typing import Optional, List
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode, Fragment, Node


class NavLink(BaseComponent):
    """Navigation link component."""

    def render(self) -> ElementNode:
        """Render nav link as Tvesa component."""
        text = self.get_prop("text", "Link")
        url = self.get_prop("url", "#")
        active = self.get_prop("active", False)
        icon = self.get_prop("icon")

        all_classes = self.get_classes(
            "nav-link",
            active="active" if active else "",
        )

        children: List[Node] = []

        if icon:
            children.append(
                ElementNode(
                    "i",
                    attributes={"class": icon},
                )
            )
            children.append(TextNode(" "))

        children.append(TextNode(str(text)))

        return ElementNode(
            "a",
            attributes={"href": url, "class": all_classes},
            children=children,
        )


class Header(BaseComponent):
    """Header/Navigation bar component."""

    def render(self) -> ElementNode:
        """Render header as Tvesa component."""
        brand = self.get_prop("brand", "Tvesa Dashboard")
        brand_url = self.get_prop("brand_url", "/")
        links = self.get_prop("links", [])
        user = self.get_prop("user")
        classes = self.get_prop("classes", "")

        # Build nav links
        nav_children: List[Node] = [
            ElementNode(
                "div",
                attributes={"class": "navbar-brand"},
                children=[
                    ElementNode(
                        "a",
                        attributes={"href": brand_url, "class": "brand-link"},
                        children=[TextNode(str(brand))],
                    )
                ],
            )
        ]

        # Navigation menu
        menu_children: List[Node] = []
        for link in links:
            if isinstance(link, dict):
                menu_children.append(
                    NavLink(**link)()
                )
            else:
                # Link is already a NavLink component, call it to get the node
                menu_children.append(link())

        if menu_children:
            nav_children.append(
                ElementNode(
                    "div",
                    attributes={"class": "navbar-menu"},
                    children=menu_children,
                )
            )

        # User menu
        if user:
            user_children: List[Node] = []

            if user.get("username"):
                user_children.append(
                    ElementNode(
                        "span",
                        attributes={"class": "user-name"},
                        children=[TextNode(user["username"])],
                    )
                )

            if user.get("menu_items"):
                dropdown_items: List[Node] = []
                for item in user["menu_items"]:
                    item_children: List[Node] = []
                    if item.get("icon"):
                        item_children.append(
                            ElementNode(
                                "i",
                                attributes={"class": item["icon"]},
                            )
                        )
                        item_children.append(TextNode(" "))

                    item_children.append(TextNode(item.get("label", "Item")))

                    dropdown_items.append(
                        ElementNode(
                            "a",
                            attributes={
                                "href": item.get("url", "#"),
                                "class": "dropdown-item",
                            },
                            children=item_children,
                        )
                    )

                user_children.append(
                    ElementNode(
                        "div",
                        attributes={"class": "user-dropdown"},
                        children=dropdown_items,
                    )
                )

            nav_children.append(
                ElementNode(
                    "div",
                    attributes={"class": "navbar-user"},
                    children=user_children,
                )
            )

        all_classes = self.get_classes("navbar", classes)

        return ElementNode(
            "nav",
            attributes={"class": all_classes},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "navbar-container"},
                    children=nav_children,
                )
            ],
        )


# Alias for backward compatibility
Navbar = Header

