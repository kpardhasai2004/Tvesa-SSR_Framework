"""
Component Registry for Hydration

Maps server components to their client-side names for hydration.
"""

from typing import Dict, Type, Optional


class ComponentRegistry:
    """
    Registry mapping server components to client component names.
    
    Used by the renderer to emit hydration calls:
        __pyr_hydrate(id, componentName, props)
    """

    def __init__(self):
        self._components: Dict[str, str] = {}
        self._types: Dict[Type, str] = {}

    def register(self, name: str, component_class: Type) -> None:
        """
        Register a server component with its client name.
        
        Args:
            name: The client-side component name (e.g., "Counter")
            component_class: The server component class
            
        Example:
            registry.register("Counter", CounterComponent)
        """
        self._components[component_class.__name__] = name
        self._types[component_class] = name

    def get_client_name(self, component_class: Type) -> Optional[str]:
        """
        Get the client-side name for a component.
        
        Args:
            component_class: The server component class
            
        Returns:
            The client component name, or None if not registered
        """
        return self._types.get(component_class)

    def is_registered(self, component_class: Type) -> bool:
        """Check if a component is registered for hydration."""
        return component_class in self._types

    def clear(self) -> None:
        """Clear all registrations."""
        self._components.clear()
        self._types.clear()


# Global registry instance
_global_registry: Optional[ComponentRegistry] = None


def get_component_registry() -> ComponentRegistry:
    """Get or create the global component registry."""
    global _global_registry
    if _global_registry is None:
        _global_registry = ComponentRegistry()
    return _global_registry
