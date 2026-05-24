# API Reference

A single source of truth for Tvesa public APIs.

## Core APIs

### `Component`

```python
class Component:
    cache_enabled: bool = False
    cache_ttl: int | None = None
    assets: dict | None = None
    hydrate: bool = False

    def __init__(self, **props: Any) -> None: ...
    def render(self) -> Node | Awaitable[Node]: ...
    def cache_key(self) -> str: ...
    def __call__(self) -> Any: ...
```

- `props`: user-provided component inputs.
- `render()`: should return a `Node`, `Fragment`, or awaitable node.
- `cache_key()`: override to provide custom caching semantics.

### `Node`

```python
class Node:
    def __init__(self, tag: str, attributes: dict, children: list) -> None: ...
```

- `tag`: HTML tag name.
- `attributes`: HTML attributes dictionary.
- `children`: list of `Node`, `TextNode`, or `Fragment` children.

### `TextNode`

```python
class TextNode:
    def __init__(self, text: str) -> None: ...
```

- `text`: automatically escaped to protect against XSS.

### `Fragment`

```python
class Fragment:
    def __init__(self, attributes: dict, children: list) -> None: ...
```

- Renders children without an enclosing element.

## Rendering APIs

### `render(component)`

```python
def render(component: Component) -> str: ...
```

- Renders a component tree to an HTML string.
- Blocks until the render is complete.
- Ideal for small synchronous pages.

### `stream(component)`

```python
async def stream(component: Component) -> AsyncIterator[str]: ...
```

- Streams HTML chunks asynchronously.
- Use for large pages or async components.
- Returns chunks in the order of render completion.

## Streaming APIs

### `Suspense`

```python
class Suspense:
    def __init__(self, component: Component, fallback: Node) -> None: ...
```

- Wrap async components with a fallback UI.
- Useful for progressive loading.

### `ErrorBoundary`

```python
class ErrorBoundary:
    def __init__(self, component: Component, fallback: Node) -> None: ...
```

- Catches exceptions during component render.
- Renders fallback content when errors occur.

## Adapter APIs

### FastAPI

```python
from tvesa.adapters.fastapi import TvesaFastAPI

tvesa = TvesaFastAPI()

@app.get("/")
async def home():
    return await tvesa.component_response(HomePage)
```

### Flask

```python
from tvesa.adapters.flask import Tvesa

tvesa = Tvesa(app)

@app.route("/")
def home():
    return tvesa.render_component(HomePage)
```

### Django

```python
from tvesa.adapters.django import TvesaDjango

tvesa = TvesaDjango()
```

### ASGI

Refer to the adapter integration docs in [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md).

## Reactive APIs

### `Signal`

```python
class Signal:
    def __init__(self, value: Any) -> None: ...
```

- Wraps a reactive value.
- Components can read signals to update automatically.

### `signal(value)`

```python
def signal(value: Any) -> Signal: ...
```

- Convenience helper for signal creation.

## Hydration APIs

### `hydrate`

- Set `hydrate = True` on a component to include client hydration metadata.
- Hydration is managed by the runtime in `tvesa/client/runtime.js`.

### `Context`

```python
class Context:
    def __init__(self, name: str, default: Any = None) -> None: ...
```

### `get_current_context()` / `set_context()`

```python
def get_current_context() -> Any: ...
def set_context(value: Any) -> None: ...
```

- Pass application state through component trees.
- Useful for theme, user, or request-scoped values.

## Utility APIs

### HTML helpers

```python
from tvesa import div, span, button, form
```

- Use tag helpers for concise markup.
- Equivalent to `Node("tag", attrs, children)`.

### Asset registration

Use the asset utilities to register CSS/JS dependencies and runtime assets.

## Error Handling APIs

### ErrorBoundary

See `ErrorBoundary` above.

### Exception behavior

- Render-time exceptions are surfaced through boundaries.
- Unhandled exceptions should be caught by adapter-level middleware.

## Configuration APIs

### Component configuration

- `cache_enabled`: enable or disable caching.
- `cache_ttl`: cache lifetime in seconds.
- `assets`: associated CSS/JS assets.
- `hydrate`: enable hydration.

## Type Definitions

Use type hints for public APIs to improve editor experience.

- `Component` classes accept `**props: Any`
- `Node` attributes are `dict[str, Any]`
- Render outputs are `str` or `AsyncIterator[str]`

## Examples

### Basic render

```python
from tvesa import Component, Node, TextNode, render

class HomePage(Component):
    def render(self):
        return Node("div", {}, [TextNode("Hello")])

html = render(HomePage())
```

### FastAPI integration

```python
from fastapi import FastAPI
from tvesa.adapters.fastapi import TvesaFastAPI

app = FastAPI()
tvesa = TvesaFastAPI()

@app.get("/")
async def home():
    return await tvesa.component_response(HomePage)
```

## Best Practices

- Prefer small, reusable components.
- Keep render functions pure.
- Use `ErrorBoundary` for unstable child components.
- Stream large results with `stream()`.
- Keep hydration payloads minimal.
