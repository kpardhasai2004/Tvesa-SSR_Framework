"""Home/Landing page - Tvesa component."""
from app.components.base import BaseComponent
from app.components.layout import PageLayout
from app.components.card import Card
from app.components.button import Button
from tvesa.core.node import ElementNode, TextNode, Fragment, Node
from typing import List


class HomePage(BaseComponent):
    """Home/landing page component."""

    def render(self) -> ElementNode:
        """Render home page."""
        navbar_config = {
            "brand": "Tvesa Dashboard",
            "brand_url": "/",
            "links": [
                {
                    "text": "Home",
                    "url": "/",
                    "active": True,
                },
                {
                    "text": "Login",
                    "url": "/login",
                },
            ],
        }

        # Hero section
        hero = ElementNode(
            "section",
            attributes={"class": "hero py-5"},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "container"},
                    children=[
                        ElementNode(
                            "div",
                            attributes={"class": "row align-items-center"},
                            children=[
                                ElementNode(
                                    "div",
                                    attributes={"class": "col-md-6"},
                                    children=[
                                        ElementNode(
                                            "h1",
                                            attributes={"class": "hero-title display-4 mb-4"},
                                            children=[
                                                TextNode("Welcome to Tvesa Dashboard")
                                            ],
                                        ),
                                        ElementNode(
                                            "p",
                                            attributes={"class": "hero-subtitle lead mb-4 text-muted"},
                                            children=[
                                                TextNode(
                                                    "A modern SaaS analytics dashboard built with FastAPI and Tvesa SSR"
                                                )
                                            ],
                                        ),
                                        ElementNode(
                                            "div",
                                            attributes={"class": "hero-actions"},
                                            children=[
                                                ElementNode(
                                                    "a",
                                                    attributes={
                                                        "href": "/login",
                                                        "class": "btn btn-primary btn-lg me-3",
                                                    },
                                                    children=[TextNode("Sign In")],
                                                ),
                                                ElementNode(
                                                    "a",
                                                    attributes={
                                                        "href": "#features",
                                                        "class": "btn btn-outline-secondary btn-lg",
                                                    },
                                                    children=[TextNode("Learn More")],
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                                ElementNode(
                                    "div",
                                    attributes={"class": "col-md-6"},
                                    children=[
                                        ElementNode(
                                            "svg",
                                            attributes={
                                                "viewBox": "0 0 400 300",
                                                "class": "hero-svg",
                                            },
                                            children=[
                                                ElementNode(
                                                    "rect",
                                                    attributes={
                                                        "x": "50",
                                                        "y": "50",
                                                        "width": "300",
                                                        "height": "200",
                                                        "fill": "#e0e7ff",
                                                        "rx": "8",
                                                    },
                                                ),
                                                ElementNode(
                                                    "circle",
                                                    attributes={
                                                        "cx": "100",
                                                        "cy": "100",
                                                        "r": "20",
                                                        "fill": "#6366f1",
                                                    },
                                                ),
                                                ElementNode(
                                                    "circle",
                                                    attributes={
                                                        "cx": "300",
                                                        "cy": "120",
                                                        "r": "15",
                                                        "fill": "#8b5cf6",
                                                    },
                                                ),
                                                ElementNode(
                                                    "circle",
                                                    attributes={
                                                        "cx": "200",
                                                        "cy": "180",
                                                        "r": "25",
                                                        "fill": "#3b82f6",
                                                    },
                                                ),
                                            ],
                                        )
                                    ],
                                ),
                            ],
                        )
                    ],
                )
            ],
        )

        # Features section
        features = ElementNode(
            "section",
            attributes={"class": "features py-5", "id": "features"},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "container"},
                    children=[
                        ElementNode(
                            "h2",
                            attributes={"class": "text-center mb-5 display-5"},
                            children=[TextNode("Features")],
                        ),
                        ElementNode(
                            "div",
                            attributes={"class": "row g-4"},
                            children=[
                                self._feature_card("Advanced Analytics", "Real-time analytics with comprehensive insights"),
                                self._feature_card("User Management", "Complete user administration and access control"),
                                self._feature_card("Secure", "Enterprise-grade security with JWT authentication"),
                                self._feature_card("Fast & Responsive", "Optimized for performance and mobile devices"),
                                self._feature_card("Customizable", "Fully configurable dashboard and settings"),
                                self._feature_card("RESTful API", "Complete API for programmatic access"),
                            ],
                        ),
                    ],
                )
            ],
        )

        # Tech stack section
        tech_stack = ElementNode(
            "section",
            attributes={"class": "tech-stack py-5 bg-light"},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "container"},
                    children=[
                        ElementNode(
                            "h2",
                            attributes={"class": "text-center mb-5 display-5"},
                            children=[TextNode("Built With Modern Technologies")],
                        ),
                        ElementNode(
                            "div",
                            attributes={"class": "tech-list text-center"},
                            children=[
                                ElementNode(
                                    "span",
                                    attributes={"class": "badge bg-secondary me-2 mb-2"},
                                    children=[TextNode("FastAPI")],
                                ),
                                ElementNode(
                                    "span",
                                    attributes={"class": "badge bg-secondary me-2 mb-2"},
                                    children=[TextNode("Python 3.10+")],
                                ),
                                ElementNode(
                                    "span",
                                    attributes={"class": "badge bg-secondary me-2 mb-2"},
                                    children=[TextNode("JWT Auth")],
                                ),
                                ElementNode(
                                    "span",
                                    attributes={"class": "badge bg-secondary me-2 mb-2"},
                                    children=[TextNode("Async/Await")],
                                ),
                                ElementNode(
                                    "span",
                                    attributes={"class": "badge bg-secondary me-2 mb-2"},
                                    children=[TextNode("Tvesa SSR")],
                                ),
                            ],
                        ),
                    ],
                )
            ],
        )

        return PageLayout(
            title="Tvesa Dashboard",
            navbar=navbar_config,
            content=[hero, features, tech_stack],
        )()

    def _feature_card(self, title: str, description: str) -> ElementNode:
        """Helper to create feature card."""
        return ElementNode(
            "div",
            attributes={"class": "col-md-4"},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "card h-100 border-0 shadow-sm"},
                    children=[
                        ElementNode(
                            "div",
                            attributes={"class": "card-body"},
                            children=[
                                ElementNode(
                                    "h5",
                                    attributes={"class": "card-title"},
                                    children=[TextNode(title)],
                                ),
                                ElementNode(
                                    "p",
                                    attributes={"class": "card-text text-muted"},
                                    children=[TextNode(description)],
                                ),
                            ],
                        )
                    ],
                )
            ],
        )


def render_home_page() -> str:
    """Render home page as static HTML."""
    return """<!DOCTYPE html>
<html>
<head>
    <title>Tvesa Dashboard - Home</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container py-5">
        <h1>Welcome to Tvesa Dashboard</h1>
        <p class="lead">A modern SaaS analytics dashboard built with FastAPI and Tvesa SSR</p>
        <p><a href="/dashboard" class="btn btn-primary">Go to Dashboard</a></p>
    </div>
</body>
</html>"""
