# Developer Guide

A complete workflow guide for building, extending, and maintaining Tvesa projects.

## 1. Development Environment Setup

1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:

```bash
pip install -r requirements-dev.txt
```

3. Install the package in editable mode:

```bash
pip install -e .
```

4. Verify setup:

```bash
pytest tests/
```

## 2. Project Structure Overview

Key folders:

- `tvesa/` – Main framework package
- `tests/` – Unit and integration tests
- `examples/` – Reference integrations
- `benchmarks/` – Performance measurement
- `docs/` – Active developer documentation
- `archive/docs/` – Historical and merged documentation

## 3. Development Workflow

Recommended flow:

1. Create a branch for the feature or fix.
2. Add or update tests before implementation.
3. Run linting and formatting.
4. Execute the relevant test suite.
5. Update `docs/` when public APIs or workflows change.

### Common commands

```bash
pytest tests/
ruff check --fix tvesa/ tests/
black tvesa/ tests/
mypy tvesa/
```

## 4. Component System

Components are the core building blocks.

```python
from tvesa import Component, Node, TextNode

class HelloWorld(Component):
    def render(self):
        return Node("div", {"class": "hero"}, [
            Node("h1", {}, [TextNode("Hello, Tvesa!")])
        ])
```

### Best practices

- Use `props` for inputs.
- Keep rendering idempotent.
- Prefer small reusable components.
- Avoid heavy computation in `render()`.

## 5. Rendering Lifecycle

Rendering follows this flow:

1. `Component.__init__` initializes props.
2. `Component.render()` returns a node tree.
3. Renderer converts nodes to HTML or stream.
4. Hydration metadata is attached when enabled.

For full details, see [API_REFERENCE.md](API_REFERENCE.md#rendering-apis).

## 6. Streaming Architecture

Tvesa supports asynchronous streaming for progressive HTML.

- Stream large pages in chunks.
- Reduce time-to-first-byte.
- Keep the browser responsive.

Use `stream()` for async components and long responses.

## 7. Hydration System

Hydration bridges server-rendered HTML and client interactivity.

- `hydrate=True` components emit hydration metadata.
- Runtime scripts in `tvesa/client/` attach event handlers.
- Use `hydration/registry.py` and `serializer.py` for props serialization.

See [API_REFERENCE.md](API_REFERENCE.md#hydration-apis) for hydration APIs.

## 8. State Management

Tvesa supports reactive signals and context propagation.

- Use `Signal` for local reactive state.
- Use `Context` for application-scoped values.
- Keep state updates isolated to individual components.

Example:

```python
from tvesa import Signal, signal

count = signal(0)
```

## 9. Testing Strategy

Tests should cover:

- Component rendering behavior
- Adapter response generation
- Streaming and hydration output
- Error boundary handling
- Reactive updates

### Example test command

```bash
pytest tests/ --maxfail=1 -q
```

## 10. Debugging

When debugging:

- Reproduce the issue with a small component.
- Check component props and tree structure.
- Use explicit error boundaries to surface failures.
- Inspect rendered HTML output.

## 11. Performance Best Practices

- Use streaming for large or async pages.
- Enable component caching for stable fragments.
- Avoid expensive operations inside `render()`.
- Keep hydration payloads small.

## 12. Coding Standards

Follow these conventions:

- Use consistent Markdown headings in docs.
- Keep examples minimal and idiomatic.
- Use explicit imports and type hints where useful.
- Prefer short sections and clear prose.

## 13. Contribution Workflow

1. Fork or branch the repository.
2. Implement the change.
3. Add tests.
4. Update docs if behavior changes.
5. Open a pull request with a clear description.

## 14. Release Workflow

1. Bump version in `pyproject.toml`.
2. Update `CHANGELOG.md`.
3. Run the full test suite.
4. Build distributions:

```bash
python -m build
```

5. Publish with Twine:

```bash
python -m twine upload dist/*
```

## 15. Common Development Patterns

### Composition

Use nested components to keep structure clean.

### Conditional rendering

Return `Fragment` or conditional node trees rather than deeply nested logic.

### Adapter integration

Keep framework adapter code small and use the core API for rendering.

## 16. Troubleshooting

- If a component fails to render, wrap it in `ErrorBoundary`.
- If hydration fails, verify component IDs and JSON serialization.
- If streaming stalls, isolate the async component and test it directly.

---

For API details, see [API_REFERENCE.md](API_REFERENCE.md).
For architecture guidance, see [ARCHITECTURE.md](ARCHITECTURE.md).
For UI and styling patterns, see [UI_GUIDE.md](UI_GUIDE.md).
