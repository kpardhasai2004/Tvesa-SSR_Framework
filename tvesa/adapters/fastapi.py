"""
Tvesa FastAPI Adapter

Integrates Tvesa streaming and hydration with FastAPI.

Example:

    from fastapi import FastAPI
    from fastapi.responses import HTMLResponse
    from tvesa.adapters.fastapi import component_response
    from tvesa.core.component import Component
    
    app = FastAPI()
    
    @app.get("/", response_class=HTMLResponse)
    async def home():
        return await component_response(HomePage)
"""

from fastapi import Response
from fastapi.responses import StreamingResponse, HTMLResponse
from tvesa.renderer.astream import AsyncStreamRenderer
from tvesa.hydration import get_component_registry
from tvesa.core.renderer import AsyncRenderer


class TvesaFastAPI:
    """FastAPI integration for Tvesa."""

    def __init__(self, debug: bool = False):
        """
        Initialize FastAPI adapter.
        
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
        component,
        props: dict = None,
        status_code: int = 200,
        include_runtime: bool = True,
    ) -> StreamingResponse:
        """
        Render a component to streaming response.

        Args:
            component: Component class or instance
            props: Props to pass to component
            status_code: HTTP status code
            include_runtime: Include hydration runtime script

        Returns:
            FastAPI StreamingResponse

        Example:
            @app.get("/", response_class=StreamingResponse)
            async def home():
                return await tvesa.component_response(HomePage)
        """
        # Instantiate component if needed
        if isinstance(component, type):
            instance = component(**(props or {}))
        else:
            instance = component

        async def generate():
            """Stream component chunks."""
            renderer = self._get_renderer()

            async for chunk in renderer.stream(instance):
                yield chunk

            # Include runtime if requested
            if include_runtime:
                yield self._get_runtime_script()

        return StreamingResponse(
            generate(),
            media_type="text/html",
            status_code=status_code,
        )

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


# Convenience instance
_Tvesa = TvesaFastAPI()


async def component_response(
    component,
    props: dict = None,
    status_code: int = 200,
    include_runtime: bool = True,
) -> StreamingResponse:
    """
    Render a component to FastAPI StreamingResponse.

    Example:
        @app.get("/", response_class=StreamingResponse)
        async def home():
            return await component_response(HomePage)
    """
    return await _Tvesa.component_response(
        component, props, status_code, include_runtime
    )


async def Tvesa_response(component):
    """
    FastAPI adapter for Tvesa components.
    """
    renderer = AsyncRenderer()
    html = await renderer.render(component)
    return HTMLResponse(content=html)
