"""
Tvesa - A modern async server-side rendering engine for Python.

Tvesa provides a component-based architecture with streaming capabilities,
hydration support, and framework-agnostic adapters for FastAPI, Flask, and Django.

Example:
    >>> from tvesa import Component, Node, TextNode
    >>> 
    >>> class HelloWorld(Component):
    ...     def render(self):
    ...         return Node("h1", {}, [TextNode("Hello, Tvesa!")])
    
Stable APIs:
    - Component: Base component class
    - Node/TextNode/Fragment: Node types for rendering
    - render/stream: Rendering functions
    - Context: Component context
    - Suspense: Async boundary
    - ErrorBoundary: Error handling
    
Adapters:
    - FastAPI: from tvesa.adapters.fastapi import TvesaFastAPI
    - Flask: from tvesa.adapters.flask import Tvesa
    - Django: from tvesa.adapters.django import TvesaDjango
    - ASGI: from tvesa.adapters.asgi import TvesaASGI
"""

__version__ = "0.1.0"
__author__ = "Pardha Sai Kapaganti"
__license__ = "MIT"

# ============================================================================
# Core Stable APIs
# ============================================================================

from tvesa.core.component import Component
from tvesa.core.node import Node, TextNode, Fragment, ElementNode
from tvesa.core.renderer import render
from tvesa.core.stream import stream
from tvesa.core.context import Context, get_current_context, set_context
from tvesa.core.suspense import Suspense
from tvesa.core.error import ErrorBoundary

# ============================================================================
# Reactive (Stable with clear disclaimers)
# ============================================================================

from tvesa.reactive.signal import Signal, signal

# ============================================================================
# HTML Utilities
# ============================================================================

from tvesa.html.tags import (
    div, span, p, h1, h2, h3, h4, h5, h6,
    button, input, form, label, a, img,
    ul, ol, li, table, tr, td, th
)
from tvesa.html.attributes import html_attributes

# ============================================================================
# Public API
# ============================================================================

__all__ = [
    # Core components and nodes
    "Component",
    "Node",
    "ElementNode",
    "TextNode",
    "Fragment",
    
    # Rendering
    "render",
    "stream",
    
    # Context and state
    "Context",
    "get_current_context",
    "set_context",
    
    # Async boundaries
    "Suspense",
    "ErrorBoundary",
    
    # Reactive
    "Signal",
    "signal",
    
    # HTML helpers
    "div", "span", "p", "h1", "h2", "h3", "h4", "h5", "h6",
    "button", "input", "form", "label", "a", "img",
    "ul", "ol", "li", "table", "tr", "td", "th",
    "html_attributes",
]
