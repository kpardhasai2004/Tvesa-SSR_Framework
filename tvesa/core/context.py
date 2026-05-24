from __future__ import annotations

from contextvars import ContextVar
from typing import Any, Dict, Optional


class RenderContext:
    """
    Holds request-scoped rendering data.

    Accessible from any component during render cycle.
    """

    def __init__(self, initial: Optional[Dict[str, Any]] = None) -> None:
        self._data: Dict[str, Any] = initial or {}
        self._errors: list[Exception] = []

    # -----------------------------------
    # Data Access
    # -----------------------------------
    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def update(self, values: Dict[str, Any]) -> None:
        self._data.update(values)

    def all(self) -> Dict[str, Any]:
        return dict(self._data)

    # -----------------------------------
    # Error Tracking
    # -----------------------------------
    def add_error(self, error: Exception) -> None:
        self._errors.append(error)

    def errors(self) -> list[Exception]:
        return list(self._errors)

    def has_errors(self) -> bool:
        return bool(self._errors)

    # -----------------------------------
    # Debug
    # -----------------------------------
    def __repr__(self) -> str:
        return f"RenderContext(data={self._data}, errors={self._errors})"


# Async-safe context storage
_current_context: ContextVar[Optional[RenderContext]] = ContextVar(
    "Tvesa_context",
    default=None,
)


def get_current_context() -> RenderContext:
    ctx = _current_context.get()
    if ctx is None:
        raise RuntimeError(
            "No active RenderContext. "
            "Use context manager or renderer to initialize it."
        )
    return ctx


def set_context(context: RenderContext) -> None:
    """Set the current render context."""
    _current_context.set(context)


class use_context:
    """
    Context manager to bind a RenderContext
    to the current async execution scope.
    """

    def __init__(self, context: RenderContext) -> None:
        self._context = context
        self._token = None

    def __enter__(self) -> RenderContext:
        self._token = _current_context.set(self._context)
        return self._context

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        _current_context.reset(self._token)

    async def __aenter__(self) -> RenderContext:
        self._token = _current_context.set(self._context)
        return self._context

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        _current_context.reset(self._token)


class Context:
    """
    Context system for passing data down the component tree.
    """

    def __init__(self, default=None):
        self.default = default
        self.value = default

    def provide(self, value):
        self.value = value

    def consume(self):
        return self.value
