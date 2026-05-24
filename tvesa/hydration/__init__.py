"""
Tvesa Hydration System

Handles server-side component registration and hydration ID/props generation
for client-side component mounting.
"""

from tvesa.hydration.registry import get_component_registry
from tvesa.hydration.ids import HydrationIDGenerator
from tvesa.hydration.serializer import serialize_props, is_serializable

__all__ = [
    "get_component_registry",
    "HydrationIDGenerator",
    "serialize_props",
    "is_serializable",
]
