"""
Tvesa ASGI Adapter

Integrates Tvesa streaming and hydration with ASGI.

Example:

    from tvesa.adapters.asgi import ASGIApp
    from tvesa.core.component import Component
    
    app = ASGIApp()
    
    @app.route("/")
    async def home(scope, receive, send):
        return await app.component_response(HomePage)
"""

import json
from tvesa.renderer.astream import AsyncStreamRenderer


class TvesaASGI:
    """ASGI integration for Tvesa."""

    def __init__(self, debug: bool = False):
        """
        Initialize ASGI adapter.
        
        Args:
            debug: Enable debug logging
        """
        self.debug = debug
        self._renderer = None

    def _get_renderer(self) -> AsyncStreamRenderer:
        """Get or create renderer instance."""
        if self._renderer is None:
            self._renderer = AsyncStreamRenderer(debug=self.debug)
        return self._renderer

    async def component_response(
        self,
        scope,
        receive,
        send,
        component,
        props: dict = None,
        status: int = 200,
        include_runtime: bool = True,
    ) -> None:
        """
        Render a component to ASGI response.

        Args:
            scope: ASGI scope
            receive: ASGI receive callable
            send: ASGI send callable
            component: Component class or instance
            props: Props to pass to component
            status: HTTP status code
            include_runtime: Include hydration runtime script

        Example:
            async def home(scope, receive, send):
                tvesa = TvesaASGI()
                await tvesa.component_response(
                    scope, receive, send,
                    HomePage
                )
        """
        # Instantiate component if needed
        if isinstance(component, type):
            instance = component(**(props or {}))
        else:
            instance = component

        # Send HTTP response start
        await send(
            {
                "type": "http.response.start",
                "status": status,
                "headers": [
                    [b"content-type", b"text/html; charset=utf-8"],
                    [b"cache-control", b"no-cache"],
                ],
            }
        )

        # Stream component
        renderer = self._get_renderer()
        async for chunk in renderer.stream(instance):
            if chunk:
                await send(
                    {
                        "type": "http.response.body",
                        "body": chunk.encode("utf-8"),
                        "more_body": True,
                    }
                )

        # Include runtime if requested
        if include_runtime:
            runtime_script = self._get_runtime_script()
            await send(
                {
                    "type": "http.response.body",
                    "body": runtime_script.encode("utf-8"),
                    "more_body": False,
                }
            )
        else:
            await send({"type": "http.response.body", "body": b"", "more_body": False})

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


class ASGIApp:
    """Simple ASGI application for Tvesa."""

    def __init__(self, debug: bool = False):
        self.debug = debug
        self.Tvesa = TvesaASGI(debug=debug)
        self.routes = {}

    def route(self, path: str):
        """Decorator to register routes."""

        def decorator(func):
            self.routes[path] = func
            return func

        return decorator

    async def __call__(self, scope, receive, send):
        """ASGI callable."""
        if scope["type"] != "http":
            return

        path = scope.get("path", "/")
        handler = self.routes.get(path)

        if not handler:
            # 404 response
            await send(
                {
                    "type": "http.response.start",
                    "status": 404,
                    "headers": [[b"content-type", b"text/plain"]],
                }
            )
            await send(
                {"type": "http.response.body", "body": b"Not Found"}
            )
            return

        # Call handler
        await handler(scope, receive, send)


# Convenience instance
_Tvesa = TvesaASGI()


async def component_response(
    scope,
    receive,
    send,
    component,
    props: dict = None,
    status: int = 200,
    include_runtime: bool = True,
) -> None:
    """
    Render a component to ASGI response.

    Example:
        async def home(scope, receive, send):
            from tvesa.adapters.asgi import component_response
            await component_response(scope, receive, send, HomePage)
    """
    await _Tvesa.component_response(
        scope, receive, send, component, props, status, include_runtime
    )
