# Tvesa

Tvesa is a modern Python async streaming server-side rendering engine for building reusable component-driven web applications with hydration support and framework adapters.

## Project Overview

- **Async streaming SSR** with progressive HTML delivery.
- **Component architecture** for reusable UI building blocks.
- **Hydration-ready** client runtime for interactive pages.
- **Framework-agnostic adapters** for FastAPI, Flask, Django, and ASGI.
- **Reactive state management** with signals and context.
- **Polished example applications** for Flask and Django with dashboard-style UIs.

## Features

- Component-based rendering
- Incremental streaming for large pages
- Error boundaries and suspense
- Client-side hydration support
- FastAPI / Flask / Django adapters
- Lightweight HTML helper API
- Asset registry and runtime injection
- Dashboard-style sample apps with metrics, recent records, and a theme toggle

## Installation

```bash
pip install tvesa
```

For framework support:

```bash
pip install tvesa[fastapi]
pip install tvesa[flask]
pip install tvesa[django]
```

## Quick Start Example

```python
from tvesa import Component, Node, TextNode, render

class HelloWorld(Component):
    def render(self):
        return Node("div", {"class": "hero"}, [
            Node("h1", {}, [TextNode("Hello, Tvesa!")])
        ])

html = render(HelloWorld())
```

## Framework Integration Example

### FastAPI

```python
from fastapi import FastAPI
from tvesa.adapters.fastapi import TvesaFastAPI
from tvesa import Component, Node, TextNode

app = FastAPI()
tvesa = TvesaFastAPI()

class HomePage(Component):
    def render(self):
        return Node("div", {}, [TextNode("Hello from FastAPI")])

@app.get("/")
async def home():
    return await tvesa.component_response(HomePage)
```

### Flask

```python
from flask import Flask
from tvesa.adapters.flask import Tvesa
from tvesa import Component, Node, TextNode

app = Flask(__name__)
tvesa = Tvesa(app)

class HomePage(Component):
    def render(self):
        return Node("div", {}, [TextNode("Hello from Flask")])

@app.route("/")
def home():
    return tvesa.render_component(HomePage)
```

## Example Applications

- [flask_tvesa_app](flask_tvesa_app) - a polished Flask sample with a dashboard, quick actions, search insights, and a dark/light theme switch.
- [django_tvesa_app](django_tvesa_app) - a Django sample that mirrors the same experience with recent records and themed layouts.

## Folder Structure

- `tvesa/` - core framework package
- `docs/` - active documentation
- `Docs/` - consolidated project documentation set
- `flask_tvesa_app/` - Flask sample application
- `django_tvesa_app/` - Django sample application
- `tests/` - test suite
- `benchmarks/` - performance benchmarks

## Links to Advanced Documentation

- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [API Reference](docs/API_REFERENCE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [UI Guide](docs/UI_GUIDE.md)

## Basic Development Commands

```bash
pip install -r requirements-dev.txt
pytest tests/
ruff check --fix tvesa/ tests/
black tvesa/ tests/
mypy tvesa/
```

---

For full architecture details, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
For API reference, see [docs/API_REFERENCE.md](docs/API_REFERENCE.md).
For component and workflow guidance, see [docs/DEVELOPER_GUIDE.md](docs/DEVELOPER_GUIDE.md).
For UI patterns, see [docs/UI_GUIDE.md](docs/UI_GUIDE.md).
