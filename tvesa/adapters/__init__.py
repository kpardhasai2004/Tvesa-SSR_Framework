"""
Tvesa Framework Adapters

Adapters for integrating Tvesa with popular Python web frameworks:

- flask.py: Flask adapter with streaming and hydration
- fastapi.py: FastAPI adapter with streaming and hydration
- django.py: Django adapter with streaming and hydration
- asgi.py: Raw ASGI adapter with streaming and hydration
- examples.py: Comprehensive examples for all frameworks

Usage examples are available in examples.py:

    # Flask
    from tvesa.adapters.flush import tvesa
    Tvesa = Tvesa(flask_app)
    
    # FastAPI
    from tvesa.adapters.fastapi import component_response
    return await component_response(MyComponent)
    
    # Django
    from tvesa.adapters.django import component_response
    return component_response(MyComponent)
    
    # ASGI
    from tvesa.adapters.asgi import ASGIApp
    app = ASGIApp()
"""

from tvesa.adapters.flask import tvesa as FlaskTvesa
from tvesa.adapters.fastapi import component_response as fastapi_component_response
from tvesa.adapters.django import component_response as django_component_response
from tvesa.adapters.asgi import ASGIApp, component_response as asgi_component_response

__all__ = [
    "FlaskTvesa",
    "fastapi_component_response",
    "django_component_response",
    "ASGIApp",
    "asgi_component_response",
]
