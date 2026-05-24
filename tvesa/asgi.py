from __future__ import annotations

from typing import Callable, Awaitable

from tvesa.renderer.astream import AsyncStreamRenderer
from tvesa.core.context import RenderContext, use_context


class TvesaASGI:
    """
    Full ASGI adapter for Tvesa.

    Converts a component tree into
    a streaming ASGI response.
    """

    def __init__(
        self,
        app: Callable,
        renderer: AsyncStreamRenderer | None = None,
    ) -> None:
        self.app = app
        self.renderer = renderer or AsyncStreamRenderer()

    async def __call__(self, scope, receive, send):

        if scope["type"] != "http":
            raise RuntimeError("TvesaASGI only supports HTTP")

        context = RenderContext(
            {
                "scope": scope,
                "method": scope.get("method"),
                "path": scope.get("path"),
                "headers": dict(scope.get("headers", [])),
            }
        )

        async with use_context(context):

            tree = await self._resolve_app(scope)

            await send(
                {
                    "type": "http.response.start",
                    "status": 200,
                    "headers": [
                        (b"content-type", b"text/html; charset=utf-8"),
                    ],
                }
            )

            async for chunk in self.renderer.stream(tree):
                await send(
                    {
                        "type": "http.response.body",
                        "body": chunk.encode("utf-8"),
                        "more_body": True,
                    }
                )

            # End response
            await send(
                {
                    "type": "http.response.body",
                    "body": b"",
                    "more_body": False,
                }
            )

    async def _resolve_app(self, scope):
        result = self.app(scope)

        if hasattr(result, "__await__"):
            result = await result

        return result
