# Architecture

Tvesa architecture documents the system design, rendering pipeline, component lifecycle, and framework integration.

## 1. High-Level System Design

Tvesa is organized in layers:

- **Adapters**: framework bindings for FastAPI, Flask, Django, ASGI.
- **Core Rendering Engine**: component model, node tree, renderer, stream.
- **Hydration & Assets**: client runtime, hydration IDs, asset registry.
- **HTML & Client Runtime**: HTML helpers, escaping, runtime script.

## 2. Rendering Pipeline

```
User Component
      ↓
Component.render()
      ↓
Node tree
      ↓
Renderer / Stream
      ↓
HTML output
      ↓
HTTP response
```

### Pipeline details

- `Component.render()` creates a node tree.
- The renderer walks nodes and converts them to escaped HTML.
- `stream()` yields chunks for async components.
- Hydration metadata is appended for interactive components.

## 3. Component Lifecycle

1. Initialize component with props.
2. Execute `render()`.
3. Build node tree.
4. Convert node tree to HTML.
5. Optionally attach hydration metadata.

### Lifecycle example

```python
class Card(Component):
    def render(self):
        return Node("div", {}, [TextNode("Card")])
```

## 4. Streaming Flow

Streaming is best for large pages or async operations.

- Send initial HTML skeleton.
- Stream rendered chunks as they become available.
- Flush hydration payloads incrementally.

## 5. Folder Organization

Key folders:

- `tvesa/core/` – rendering engine and components.
- `tvesa/html/` – HTML helpers and escaping.
- `tvesa/adapters/` – framework adapters.
- `tvesa/hydration/` – hydration runtime support.
- `tvesa/reactive/` – reactive state primitives.
- `tvesa/assets/` – asset registry and injection.
- `tvesa/client/` – browser runtime code.

## 6. Internal Module Responsibilities

- `core/component.py`: component base class.
- `core/node.py`: node types (`Node`, `TextNode`, `Fragment`).
- `core/renderer.py`: sync rendering to HTML.
- `core/stream.py`: async streaming.
- `html/tags.py`: HTML element helpers.
- `hydration/serializer.py`: props serialization.
- `assets/injector.py`: injects runtime assets.

## 7. FastAPI Integration

FastAPI adapter maps component responses to HTTP endpoints.

- `TvesaFastAPI` exposes `component_response()`.
- Supports both sync and async component render.
- Enables streaming and hydration metadata.

## 8. Framework Adapter Architecture

Each adapter:

- Accepts a component class or instance.
- Converts render output to framework response.
- Handles headers, streaming, and content type.
- Integrates with framework request lifecycle.

## 9. Client Hydration Architecture

Hydration flow:

1. Server renders HTML.
2. Hydration IDs are assigned to components.
3. Props are serialized to JSON.
4. Client runtime attaches behaviors.

Hydration only runs when components enable `hydrate` and runtime assets are loaded.

## 10. State Management Architecture

State flows through:

- `props`: component-local data.
- `Context`: shared values passed through subtrees.
- `Signal`: reactive values monitored by components.

Keep state updates local and minimize cross-component coupling.

## 11. Asset Pipeline

Assets are managed through registry and injection:

- Register CSS/JS assets with component metadata.
- Inject runtime scripts into rendered pages.
- Keep asset loading efficient and minimal.

## 12. Data Flow Diagrams

```
Props  Context  Signal
  \      |      /
   \     |     /
    Component tree
           ↓
       Render tree
           ↓
        HTML output
```

## 13. Request Lifecycle

1. HTTP request received by adapter.
2. Adapter resolves route and component.
3. Component renders.
4. Response is serialized.
5. Response returned to client.

## 14. Performance Considerations

- Prefer streaming for large results.
- Cache stable fragment output.
- Reduce hydration bundle size.
- Use async components only when required.

## 15. Scalability Notes

- Framework adapters keep the core decoupled.
- The renderer is framework-agnostic.
- Hydration and assets can be optimized independently.

---

See [API_REFERENCE.md](API_REFERENCE.md) for implementation details and [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) for developer workflow guidance.
