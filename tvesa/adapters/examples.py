"""
Tvesa Adapter Examples

Comprehensive examples showing hydration integration with:
- Flask
- FastAPI
- Django
- ASGI

Run each example with the respective framework installed.
"""

# =====================================================
# FLASK EXAMPLE
# =====================================================

def flask_example():
    """
    Flask example with Tvesa hydration.
    
    Install: pip install flask
    Run: python -c "from examples import flask_app; flask_app.run()"
    """
    from flask import Flask
    from tvesa.adapters.flask import Tvesa
    from tvesa.core.component import Component
    from tvesa.core.node import ElementNode, TextNode
    from tvesa.hydration import get_component_registry

    app = Flask(__name__)
    tvesa = Tvesa(app, debug=True)

    # Define components
    class Button(Component):
        hydrate = True

        def render(self):
            label = self.props.get("label", "Click me")
            return ElementNode(
                "button",
                attributes={"id": "my-button", "class": "btn"},
                children=[TextNode(label)],
            )

    class HomePage(Component):
        def render(self):
            return ElementNode(
                "html",
                children=[
                    ElementNode(
                        "head",
                        children=[
                            ElementNode(
                                "title", children=[TextNode("Tvesa Flask")]
                            ),
                            ElementNode(
                                "style",
                                children=[
                                    TextNode(
                                        """
    body { font-family: Arial; margin: 20px; }
    .btn { padding: 10px 20px; font-size: 16px; cursor: pointer; }
    """
                                    )
                                ],
                            ),
                        ],
                    ),
                    ElementNode(
                        "body",
                        children=[
                            ElementNode(
                                "h1", children=[TextNode("Tvesa x Flask")]
                            ),
                            ElementNode(
                                "p",
                                children=[
                                    TextNode(
                                        "This component is hydrated and interactive!"
                                    )
                                ],
                            ),
                            Button(label="Click Me (Flask)"),
                        ],
                    ),
                ],
            )

    # Register components
    registry = get_component_registry()
    registry.register("Button", Button)

    # Routes
    @app.route("/")
    def index():
        return Tvesa.render(HomePage)

    return app


# =====================================================
# FASTAPI EXAMPLE
# =====================================================

def fastapi_example():
    """
    FastAPI example with Tvesa hydration.
    
    Install: pip install fastapi uvicorn
    Run: uvicorn examples:fastapi_app --reload
    """
    from fastapi import FastAPI
    from fastapi.responses import StreamingResponse
    from tvesa.adapters.fastapi import component_response
    from tvesa.core.component import Component
    from tvesa.core.node import ElementNode, TextNode
    from tvesa.hydration import get_component_registry

    app = FastAPI()

    class Counter(Component):
        hydrate = True

        def render(self):
            count = self.props.get("count", 0)
            return ElementNode(
                "div",
                attributes={"class": "counter"},
                children=[
                    ElementNode(
                        "button",
                        attributes={"id": "counter-btn"},
                        children=[TextNode(f"Count: {count}")],
                    ),
                ],
            )

    class HomePage(Component):
        def render(self):
            return ElementNode(
                "html",
                children=[
                    ElementNode(
                        "head",
                        children=[
                            ElementNode(
                                "title",
                                children=[TextNode("Tvesa FastAPI")],
                            ),
                            ElementNode(
                                "style",
                                children=[
                                    TextNode(
                                        """
    body { font-family: Arial; margin: 20px; }
    .counter { padding: 20px; background: #f0f0f0; border-radius: 5px; }
    """
                                    )
                                ],
                            ),
                        ],
                    ),
                    ElementNode(
                        "body",
                        children=[
                            ElementNode(
                                "h1",
                                children=[TextNode("Tvesa x FastAPI")],
                            ),
                            Counter(count=42),
                        ],
                    ),
                ],
            )

    registry = get_component_registry()
    registry.register("Counter", Counter)

    @app.get("/", response_class=StreamingResponse)
    async def index():
        return await component_response(HomePage)

    return app


# =====================================================
# DJANGO EXAMPLE
# =====================================================

def django_example():
    """
    Django example with Tvesa hydration.
    
    This shows how to integrate Tvesa into Django views.
    
    urls.py:
        from tvesa_example import home
        urlpatterns = [
            path('', home),
        ]
    """
    from tvesa.adapters.django import component_response
    from tvesa.core.component import Component
    from tvesa.core.node import ElementNode, TextNode
    from tvesa.hydration import get_component_registry

    class Card(Component):
        hydrate = True

        def render(self):
            title = self.props.get("title", "Card")
            content = self.props.get("content", "No content")
            return ElementNode(
                "div",
                attributes={"class": "card"},
                children=[
                    ElementNode(
                        "h2", attributes={"class": "card-title"},
                        children=[TextNode(title)]
                    ),
                    ElementNode(
                        "p",
                        attributes={"class": "card-content"},
                        children=[TextNode(content)],
                    ),
                ],
            )

    class HomePage(Component):
        def render(self):
            return ElementNode(
                "html",
                children=[
                    ElementNode(
                        "head",
                        children=[
                            ElementNode(
                                "title",
                                children=[TextNode("Tvesa Django")],
                            ),
                        ],
                    ),
                    ElementNode(
                        "body",
                        children=[
                            ElementNode(
                                "h1",
                                children=[TextNode("Tvesa x Django")],
                            ),
                            Card(title="Card 1", content="Hello from Django!"),
                            Card(title="Card 2", content="Multiple cards!"),
                        ],
                    ),
                ],
            )

    registry = get_component_registry()
    registry.register("Card", Card)

    def home(request):
        """Django view using Tvesa."""
        return component_response(HomePage)

    return home


# =====================================================
# ASGI EXAMPLE
# =====================================================

def asgi_example():
    """
    ASGI example with Tvesa hydration.
    
    Install: pip install uvicorn
    Run: uvicorn examples:asgi_app
    """
    from tvesa.adapters.asgi import ASGIApp
    from tvesa.core.component import Component
    from tvesa.core.node import ElementNode, TextNode
    from tvesa.hydration import get_component_registry

    app = ASGIApp(debug=True)

    class Badge(Component):
        hydrate = True

        def render(self):
            label = self.props.get("label", "Badge")
            return ElementNode(
                "span",
                attributes={"class": "badge"},
                children=[TextNode(label)],
            )

    class HomePage(Component):
        def render(self):
            return ElementNode(
                "html",
                children=[
                    ElementNode(
                        "head",
                        children=[
                            ElementNode(
                                "title",
                                children=[TextNode("Tvesa ASGI")],
                            ),
                            ElementNode(
                                "style",
                                children=[
                                    TextNode(
                                        """
    .badge { display: inline-block; padding: 5px 10px; background: #007bff; 
             color: white; border-radius: 3px; margin: 5px; }
    """
                                    )
                                ],
                            ),
                        ],
                    ),
                    ElementNode(
                        "body",
                        children=[
                            ElementNode(
                                "h1",
                                children=[TextNode("Tvesa x ASGI")],
                            ),
                            Badge(label="Python"),
                            Badge(label="ASGI"),
                            Badge(label="Streaming"),
                        ],
                    ),
                ],
            )

    registry = get_component_registry()
    registry.register("Badge", Badge)

    @app.route("/")
    async def home(scope, receive, send):
        from tvesa.adapters.asgi import component_response

        await component_response(scope, receive, send, HomePage)

    return app


# =====================================================
# EXPORTS
# =====================================================

# Export Flask app
flask_app = flask_example()

# Export FastAPI app
fastapi_app = fastapi_example()

# Export ASGI app
asgi_app = asgi_example()

# Export Django view
django_home_view = django_example()
