"""
Tvesa Django Adapter

Integrates Tvesa streaming and hydration with Django.

Example:

    from django.http import StreamingHttpResponse
    from tvesa.adapters.django import component_response
    
    def home(request):
        return component_response(HomePage)
"""

from django.http import HttpResponse
from tvesa.core.renderer import render as sync_render


class TvesaDjango:
    """Django integration for Tvesa."""

    def __init__(self, debug: bool = False):
        """Initialize Django adapter."""
        self.debug = debug

    def component_response(
        self,
        component,
        props: dict = None,
        status: int = 200,
        content_type: str = "text/html; charset=utf-8",
        include_runtime: bool = True,
    ) -> HttpResponse:
        """
        Render a component to Django StreamingHttpResponse.

        Args:
            component: Component class or instance
            props: Props to pass to component
            status: HTTP status code
            content_type: Response content type
            include_runtime: Include hydration runtime script

        Returns:
            Django StreamingHttpResponse

        Example:
            from django.http import StreamingHttpResponse
            from tvesa.adapters.django import tvesaDjango
            
            Tvesa = TvesaDjango()
            
            def home(request):
                return Tvesa.component_response(HomePage)
        """
        # Instantiate component if needed
        if isinstance(component, type):
            instance = component(**(props or {}))
        else:
            instance = component

        html = sync_render(instance)
        if include_runtime:
            html = html + self._get_runtime_script()
        return HttpResponse(html, status=status, content_type=content_type)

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
_Tvesa = TvesaDjango()


def component_response(
    component,
    props: dict = None,
    status: int = 200,
    content_type: str = "text/html; charset=utf-8",
    include_runtime: bool = True,
) -> HttpResponse:
    """
    Render a component to Django StreamingHttpResponse.

    Example:
        from tvesa.adapters.django import component_response
        
        def home(request):
            return component_response(HomePage)
    """
    return _Tvesa.component_response(
        component, props, status, content_type, include_runtime
    )


async def Tvesa_response(component):
    """
    Django adapter for Tvesa components.
    """
    renderer = AsyncRenderer()
    html = await renderer.render(component)
    return HttpResponse(html, content_type="text/html")
