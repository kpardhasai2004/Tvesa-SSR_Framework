import asyncio
import inspect
from typing import AsyncGenerator, Set

from tvesa.assets.registry import AssetRegistry
from tvesa.assets.runtime import RUNTIME_JS
from tvesa.core.node import (
    ElementNode,
    Node,
    TextNode,
    Fragment,
    RendererConfig,
)
from tvesa.html.escape import escape_html
from tvesa.core.error import ErrorBoundaryNode
from tvesa.hydration.ids import HydrationIDGenerator
from tvesa.hydration.registry import get_component_registry
from tvesa.hydration.serializer import serialize_props

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "param", "source",
    "track", "wbr"
}


class AsyncStreamRenderer:

    def __init__(self, debug: bool | None = None):
        self._late_queue: asyncio.Queue[str] = asyncio.Queue()
        self._pending_tasks: Set[asyncio.Task] = set()
        self._closed = False
        self._render_depth = 0
        self._render_id = id(self)
        self.debug = RendererConfig.DEBUG if debug is None else debug
        self._assets = AssetRegistry()
        
        # Hydration support
        self._hydration_calls = []
        self._hydration_id_gen = HydrationIDGenerator()
        self._component_registry = get_component_registry()
        
        # Suspense support (Phase 4)
        self._suspense_counter = 0
        self._suspense_tasks = {}  # boundary_id -> task

    # =====================================================
    # PUBLIC STREAM
    # =====================================================

    @property
    def assets(self) -> AssetRegistry:
        return self._assets

    async def stream(self, node: Node) -> AsyncGenerator[str, None]:
        main_gen = self._stream_node(node)

        try:
            # Render the main tree first to collect assets and hydration info
            async for chunk in main_gen:
                yield chunk

            # Flush late queue after main tree completes
            while not self._late_queue.empty():
                yield await self._late_queue.get()

            # Emit asset links (CSS before JS)
            asset_injection = self._render_asset_injection()
            if asset_injection:
                yield asset_injection
            
            # Emit runtime script before hydration calls
            if self._hydration_calls or self._assets._js_links or self._assets._css_links:
                yield self._render_runtime_script()
            
            # Emit hydration script if there are any hydration calls
            if self._hydration_calls:
                yield self._render_hydration_script()

        except asyncio.CancelledError:
            if self.debug:
                print("[Renderer] Stream cancelled by client.")
            await self._cleanup()
            raise

        except Exception as e:
            if self.debug:
                print("[Renderer] Unhandled render error:", e)
            await self._cleanup()
            raise

        finally:
            await self._cleanup()

    # =====================================================
    # CLEANUP
    # =====================================================

    async def _cleanup(self):
        if self._closed:
            return

        self._closed = True

        # Cancel all background tasks
        for task in list(self._pending_tasks):
            task.cancel()

        if self._pending_tasks:
            await asyncio.gather(
                *self._pending_tasks,
                return_exceptions=True
            )

        self._pending_tasks.clear()

    # =====================================================
    # NODE STREAM
    # =====================================================

    async def _stream_node(self, node: Node) -> AsyncGenerator[str, None]:
        from tvesa.core.component import Component
        from tvesa.core.suspense import SuspenseBoundary

        if node is None:
            return

        # ----------------------
        # Component (handle before recursion check)
        # ----------------------
        if isinstance(node, Component):
            self._render_depth += 1

            if self._render_depth > RendererConfig.MAX_RENDER_DEPTH:
                raise RuntimeError(
                    "Max render depth exceeded (possible recursion loop)."
                )

            try:
                # Allow component to register assets
                if hasattr(node, "_register_assets"):
                    node._register_assets(self._assets)

                result = node()

                if inspect.isawaitable(result):
                    result = await result

                # Check if component is hydratable
                is_hydratable = getattr(node, 'hydrate', False)

                if is_hydratable:
                    # Auto-register component for hydration if not already registered
                    component_type = type(node)
                    if not self._component_registry.is_registered(component_type):
                        client_name = component_type.__name__
                        self._component_registry.register(client_name, component_type)
                    
                    # Generate hydration ID
                    hydration_id = self._hydration_id_gen.next_id()
                    client_name = self._component_registry.get_client_name(component_type)
                    props_json = serialize_props(node.props)

                    # Track hydration call
                    self._hydration_calls.append({
                        'id': hydration_id,
                        'component': client_name,
                        'props': props_json,
                    })

                    # Wrap component output with hydration marker
                    yield f'<div data-pyr-id="{hydration_id}">'
                    async for chunk in self._stream_node(result):
                        yield chunk
                    yield '</div>'
                else:
                    async for chunk in self._stream_node(result):
                        yield chunk

            finally:
                self._render_depth -= 1

            return

        # ----------------------
        # Recursion Protection
        # ----------------------
        self._render_depth += 1

        if self._render_depth > RendererConfig.MAX_RENDER_DEPTH:
            raise RuntimeError(
                "Max render depth exceeded (possible recursion loop)."
            )

        if node._render_marker == self._render_id:
            raise RuntimeError(
                "Recursive node detected in render tree."
            )

        node._render_marker = self._render_id

        try:

            # ----------------------
            # ErrorBoundary
            # ----------------------
            if isinstance(node, ErrorBoundaryNode):
                try:
                    async for chunk in self._stream_node(node.children):
                        yield chunk
                except Exception:
                    async for chunk in self._stream_node(node.fallback):
                        yield chunk
                return

            # ----------------------
            # Suspense
            # ----------------------
            if isinstance(node, SuspenseBoundary):
                # Use new boundary_id for short HTML comments
                boundary_id = node.boundary_id or self._next_suspense_id()
                
                # Emit fallback immediately
                yield f"<!--suspense-start:{boundary_id}-->"
                async for chunk in self._stream_node(node.fallback):
                    yield chunk
                yield f"<!--suspense-end:{boundary_id}-->"

                # Resolve real content in background with optional timeout
                task = asyncio.create_task(
                    self._resolve_suspense(boundary_id, node.children, timeout=node.timeout)
                )

                # Track task for this boundary
                self._suspense_tasks[boundary_id] = task
                self._pending_tasks.add(task)

                def _remove_task(t):
                    self._pending_tasks.discard(t)
                    self._suspense_tasks.pop(boundary_id, None)

                task.add_done_callback(_remove_task)

                return

            # ----------------------
            # Text
            # ----------------------
            if isinstance(node, TextNode):
                yield escape_html(node.text)
                return

            # ----------------------
            # Fragment
            # ----------------------
            if isinstance(node, Fragment):
                for child in node.children:
                    async for chunk in self._stream_node(child):
                        yield chunk
                return

            # ----------------------
            # Element
            # ----------------------
            if isinstance(node, ElementNode):

                # Inject assets automatically inside <head>
                if node.tag == "head":
                    yield "<head>"

                    assets_html = self._assets.render_head_assets()
                    if assets_html:
                        yield assets_html

                    for child in node.children:
                        async for chunk in self._stream_node(child):
                            yield chunk

                    yield "</head>"
                    return

                async for chunk in self._stream_element(node):
                    yield chunk
                return

            raise TypeError(f"Unsupported node type: {type(node)}")

        finally:
            self._render_depth -= 1

    # =====================================================
    # ELEMENT STREAM
    # =====================================================

    async def _stream_element(self, node: ElementNode):
        tag = node.tag
        attrs = self._render_attributes(node.attributes)

        if tag in VOID_ELEMENTS:
            yield f"<{tag}{attrs}>"
            return

        yield f"<{tag}{attrs}>"

        for child in node.children:
            async for chunk in self._stream_node(child):
                yield chunk

        yield f"</{tag}>"

    # =====================================================
    # ATTRIBUTES
    # =====================================================

    def _render_attributes(self, attributes: dict) -> str:
        if not attributes:
            return ""

        parts = []
        for key, value in attributes.items():
            if value is True:
                parts.append(f"{key}")
            elif value in (False, None):
                continue
            else:
                escaped = escape_html(str(value))
                parts.append(f'{key}="{escaped}"')

        return " " + " ".join(parts)

    # =====================================================
    # SUSPENSE ID GENERATION
    # =====================================================

    def _next_suspense_id(self) -> str:
        """Generate unique suspense boundary ID."""
        self._suspense_counter += 1
        return f"s{self._suspense_counter}"

    # =====================================================
    # SUSPENSE RESOLUTION
    # =====================================================

    async def _resolve_suspense(self, boundary_id: str, children, timeout: float | None = None):
        """
        Resolve suspense boundary content with optional timeout.
        
        If timeout is reached, the fallback is kept visible.
        If content resolves, emit replacement marker.
        """
        try:
            # Create task for rendering children
            render_task = asyncio.create_task(self._buffer_node(children))
            
            # Apply timeout if specified
            if timeout:
                buffer = await asyncio.wait_for(render_task, timeout=timeout)
            else:
                buffer = await render_task
            
            # Emit replacement
            replacement = f"<!--suspense-replace:{boundary_id}-->{buffer}"
            await self._late_queue.put(replacement)
            
        except asyncio.TimeoutError:
            if self.debug:
                print(f"[Renderer] Suspense {boundary_id} timed out after {timeout}s")
            # Fallback remains visible, no replacement emitted
            
        except asyncio.CancelledError:
            if self.debug:
                print(f"[Renderer] Suspense {boundary_id} cancelled")
            raise
            
        except Exception as e:
            if self.debug:
                print(f"[Renderer] Suspense error in {boundary_id}: {e}")
            # Could emit error replacement here
            raise

    async def _buffer_node(self, node):
        """
        Buffer a node's complete output without streaming.
        
        Used for suspense boundary content to ensure it's complete
        before emitting replacement marker.
        """
        buffer = ""
        async for chunk in self._stream_node(node):
            buffer += chunk
        return buffer
    # =====================================================
    # HYDRATION
    # =====================================================

    def _render_asset_injection(self) -> str:
        """
        Render asset injection (CSS and JS links).
        
        Called at the beginning of the stream.
        """
        return self._assets.render_head_assets()

    def _render_runtime_script(self) -> str:
        """
        Render the runtime script tag.
        
        The runtime must load before hydration calls execute.
        """
        return f'<script src="{RUNTIME_JS}" defer></script>\n'

    def _render_hydration_script(self) -> str:
        """
        Render the hydration script block.
        
        Emits all collected hydration calls in a <script> tag.
        Waits for runtime to be ready before executing hydration.
        """
        if not self._hydration_calls:
            return ""

        lines = [
            "<script>",
            "// Wait for Tvesa runtime to be ready before hydrating",
            "function executeHydration() {",
            "  if (window.__pyr_hydrate) {",
            "    console.log('[Hydration] Runtime ready, executing hydration calls');",
        ]

        for call in self._hydration_calls:
            hydration_id = call['id']
            component_name = call['component']
            props_json = call['props']

            # Generate hydration call: __pyr_hydrate(id, componentName, props)
            line = f'    __pyr_hydrate("{hydration_id}","{component_name}",{props_json});'
            lines.append(line)

        lines.extend([
            "  } else {",
            "    console.warn('[Hydration] Runtime not ready, retrying...');",
            "    setTimeout(executeHydration, 100);",
            "  }",
            "}",
            "",
            "// Execute hydration when DOM is ready",
            "if (document.readyState === 'loading') {",
            "  document.addEventListener('DOMContentLoaded', executeHydration);",
            "} else {",
            "  setTimeout(executeHydration, 10);",
            "}",
            "</script>",
        ])

        return "\n".join(lines)
