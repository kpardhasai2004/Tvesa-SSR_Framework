/**
 * tvesa Client Hydration Runtime
 *
 * Responsible for:
 * - Mounting client components from server-rendered HTML
 * - Managing component lifecycle on the client
 * - Handling hydration calls from the server
 */

(function (window) {
  "use strict";

  /**
   * Global tvesa hydration namespace
   */
  if (!window.__pyr) {
    window.__pyr = {
      components: {},
      hydrated: {},
      debug: false,
    };
  }

  /**
   * Register a client component for hydration
   *
   * @param {string} name - Component name (e.g., "Counter")
   * @param {Object} component - Component with mount(element, props) method
   *
   * Example:
   *   __pyr.registerComponent("Counter", {
   *     mount(element, props) {
   *       element.textContent = `Count: ${props.count}`;
   *     }
   *   });
   */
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

    if (window.__pyr.debug) {
      console.log(`[tvesa] Registered component: ${name}`);
    }
  }

  /**
   * Hydrate a component on the client
   *
   * Called by the server-emitted hydration script.
   *
   * @param {string} id - Hydration ID from data-pyr-id attribute
   * @param {string} componentName - Client component name
   * @param {Object} props - Component props (JSON serialized)
   *
   * Example:
   *   __pyr_hydrate("pyr_a1b2c3d4", "Counter", {count: 0})
   */
  function hydrate(id, componentName, props) {
    if (typeof id !== "string") {
      console.error("[tvesa] Hydration ID must be a string");
      return;
    }

    if (typeof componentName !== "string") {
      console.error("[tvesa] Component name must be a string");
      return;
    }

    if (typeof props !== "object" || props === null) {
      console.error("[tvesa] Props must be an object");
      return;
    }

    // Check if already hydrated
    if (window.__pyr.hydrated[id]) {
      if (window.__pyr.debug) {
        console.warn(`[tvesa] ID already hydrated: ${id}`);
      }
      return;
    }

    // Find the DOM element
    const element = document.querySelector(`[data-pyr-id="${id}"]`);
    if (!element) {
      console.error(`[tvesa] Element not found for hydration ID: ${id}`);
      return;
    }

    // Get the component
    const component = window.__pyr.components[componentName];
    if (!component) {
      console.error(
        `[tvesa] Component not registered: ${componentName}. ` +
          `Available: ${Object.keys(window.__pyr.components).join(", ")}`
      );
      return;
    }

    try {
      // Mount the component
      component.mount(element, props);

      // Mark as hydrated
      window.__pyr.hydrated[id] = true;

      if (window.__pyr.debug) {
        console.log(
          `[tvesa] Hydrated ${componentName} [${id}]  with props:`,
          props
        );
      }
    } catch (error) {
      console.error(
        `[tvesa] Error hydrating ${componentName} [${id}]:`,
        error
      );
    }
  }

  /**
   * Global hydration function (called by server-emitted scripts)
   *
   * @param {string} id
   * @param {string} componentName
   * @param {Object} props
   */
  window.__pyr_hydrate = hydrate;

  /**
   * Global registration helper
   *
   * @param {string} name
   * @param {Object} component
   */
  window.__pyr.registerComponent = registerComponent;

  /**
   * Enable debug logging
   */
  window.__pyr.setDebug = function (enabled) {
    window.__pyr.debug = !!enabled;
    if (enabled) {
      console.log("[tvesa] Debug mode enabled");
    }
  };

  /**
   * Get hydration status
   *
   * @returns {Object} Counts of registered, hydrated components
   */
  window.__pyr.getStatus = function () {
    return {
      registered: Object.keys(window.__pyr.components).length,
      hydrated: Object.keys(window.__pyr.hydrated).length,
      components: Object.keys(window.__pyr.components),
    };
  };

  // Auto-detect and run pending hydration calls if any
  if (window.__pyr.pendingHydrations) {
    window.__pyr.debug &&
      console.log("[tvesa] Running pending hydrations...");
    for (const call of window.__pyr.pendingHydrations) {
      hydrate(call.id, call.componentName, call.props);
    }
    delete window.__pyr.pendingHydrations;
  }
})(window);
