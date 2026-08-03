"""
Tvesa Flask Adapter

Integrates Tvesa streaming and hydration with Flask.

Example:

    from flask import Flask
    from tvesa.adapters.flask import Tvesa
    from tvesa.core.component import Component
    
    app = Flask(__name__)
    tvesa = Tvesa(app)
    
    @app.route('/')
    def index():
        return tvesa.render(HomePage)
"""

import asyncio
from functools import wraps
from flask import Flask, Response, render_template_string
from tvesa.renderer.astream import AsyncStreamRenderer
from tvesa.core.node import ElementNode
from tvesa.core.renderer import AsyncRenderer


class Tvesa:
    """Flask integration for Tvesa."""

    def __init__(self, app=None, debug: bool = False):
        """
        Initialize Flask adapter.
        
        Args:
            app: Flask app instance
            debug: Enable debug logging
        """
        self.app = app
        self.debug = debug
        self._renderer = None

        if app:
            self.init_app(app)

    def init_app(self, app):
        """Initialize with an app instance."""
        self.app = app

    def _get_renderer(self) -> AsyncStreamRenderer:
        """Get or create renderer instance."""
        if self._renderer is None:
            self._renderer = AsyncStreamRenderer(debug=self.debug)
        return self._renderer

    def render(
        self,
        component,
        props: dict = None,
        status: int = 200,
        mimetype: str = "text/html",
        include_runtime: bool = True,
    ) -> Response:
        """
        Render a component to streaming response.

        Args:
            component: Component class or instance
            props: Props to pass to component
            status: HTTP status code
            mimetype: Response MIME type
            include_runtime: Include hydration runtime script

        Returns:
            Flask Response with streaming HTML

        Example:
            @app.route('/')
            def home():
                return Tvesa.render(HomePage)
        """
        # Instantiate component if needed
        if isinstance(component, type):
            instance = component(**(props or {}))
        else:
            instance = component

        def generate():
            renderer = self._get_renderer()

            async def collect_chunks():
                chunks = []
                async for chunk in renderer.stream(instance):
                    chunks.append(chunk)
                return chunks

            loop = asyncio.new_event_loop()
            try:
                asyncio.set_event_loop(loop)
                chunks = loop.run_until_complete(collect_chunks())
            finally:
                loop.close()

            for chunk in chunks:
                yield chunk

            if include_runtime:
                yield self._get_runtime_script()

        return Response(generate(), status=status, mimetype=mimetype)

    async def _async_generator(self, gen):
        """Convert async generator to sync."""
        async for chunk in gen:
            yield chunk

    def _get_runtime_script(self) -> str:
        """Get hydration runtime script tag."""
        return """
<script>
(function (window) {
  "use strict";
  if (!window.__pyr) {
    window.__pyr = {
      components: {},
      hydrated: {},
      debug: false,
    };
  }
  function registerComponent(name, component) {
    if (typeof name !== "string") {
      throw new Error("Component name must be a string");
    }
    if (typeof component !== "object" || component === null) {
      throw new Error("Component must be an object");
    }
    if (typeof component.mount !== "function") {
      throw new Error("Component must provide a mount(element, props) method");
    }
    window.__pyr.components[name] = component;
  }
  function hydrate(id, componentName, props) {
    if (typeof id !== "string") {
      console.error("[Tvesa] Hydration ID must be a string");
      return;
    }
    if (typeof componentName !== "string") {
      console.error("[Tvesa] Component name must be a string");
      return;
    }
    if (typeof props !== "object" || props === null) {
      console.error("[Tvesa] Props must be an object");
      return;
    }
    if (window.__pyr.hydrated[id]) {
      return;
    }
    const element = document.querySelector(`[data-pyr-id="${id}"]`);
    if (!element) {
      console.error(`[Tvesa] Element not found for hydration ID: ${id}`);
      return;
    }
    const component = window.__pyr.components[componentName];
    if (!component) {
      console.error(
        `[Tvesa] Component not registered: ${componentName}`
      );
      return;
    }
    try {
      component.mount(element, props);
      window.__pyr.hydrated[id] = true;
    } catch (error) {
      console.error(
        `[Tvesa] Error hydrating ${componentName} [${id}]:`,
        error
      );
    }
  }
  window.__pyr_hydrate = hydrate;
  window.__pyr.registerComponent = registerComponent;
  window.__pyr.setDebug = function (enabled) {
    window.__pyr.debug = !!enabled;
  };
  window.__pyr.getStatus = function () {
    return {
      registered: Object.keys(window.__pyr.components).length,
      hydrated: Object.keys(window.__pyr.hydrated).length,
      components: Object.keys(window.__pyr.components),
    };
  };
})(window);
</script>
"""


# Compatibility alias for older imports
# Example: from tvesa.adapters.flask import tvesa
# This keeps the public API usable while the adapter class remains Tvesa.
tvesa = Tvesa


def stream_component(include_runtime: bool = True):
    """
    Decorator to simplify component rendering.

    Example:
        @stream_component()
        def homepage(request):
            return HomePage
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            component = func(*args, **kwargs)
            Tvesa = Tvesa()
            return Tvesa.render(component, include_runtime=include_runtime)

        return wrapper

    return decorator


async def Tvesa_response(component):
    """
    Flask adapter for Tvesa components.
    """
    renderer = AsyncRenderer()
    html = await renderer.render(component)
    return Response(html, content_type="text/html")
