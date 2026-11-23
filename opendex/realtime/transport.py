"""Transport adapters for the Python realtime runtime.

The core runtime is synchronous and transport-agnostic. A caller can feed frames with
`session.receive(frame)`. This module provides a minimal protocol plus optional
`websockets` adapters:

* `WebsocketsTransport` uses the blocking client API.
* `AsyncWebsocketsTransport` uses `websockets.asyncio.client` and async methods.
* `run_async_transport` drives a session from an async transport without making the
  core asyncio-only.
"""

from __future__ import annotations

import asyncio
import json
from contextlib import suppress
from typing import Any, Protocol


async def run_transport(session: Any, transport: Any) -> None:
    """Feed a blocking transport into a session without blocking the event loop."""
    while not getattr(session, "closed", False):
        frame = await asyncio.to_thread(transport.recv)
        session.receive(frame)


class _OutboundBridge:
    """Sync facade over an async transport for the synchronous session core."""

    def __init__(self, queue: asyncio.Queue[tuple[str, Any]]) -> None:
        self._queue = queue

    def send(self, frame: dict[str, Any]) -> None:
        self._queue.put_nowait(("send", frame))

    def close(self, code: int = 1000, reason: str = "") -> None:
        self._queue.put_nowait(("close", (code, reason)))


async def run_async_transport(session: Any, transport: Any) -> None:
    """Drive a session from an async transport.

    Frames are received with ``await transport.recv()`` and passed to
    ``session.receive``. When the session has no transport of its own, outbound frames
    are forwarded with ``await transport.send`` through a small queue bridge. A
    ``None`` receive result (or a transport close after ``session.close()``) ends the
    loop.
    """
    queue: asyncio.Queue[tuple[str, Any]] = asyncio.Queue()
    bridge = _OutboundBridge(queue)
    previous = getattr(session, "transport", None)
    own_bridge = previous is None or previous is transport
    if own_bridge:
        session.transport = bridge

    async def pump_outbound() -> None:
        while True:
            action, payload = await queue.get()
            if action == "send":
                await transport.send(payload)
            else:
                code, reason = payload
                await transport.close(code, reason)
                return

    sender = asyncio.create_task(pump_outbound())
    try:
        while not getattr(session, "closed", False):
            try:
                frame = await transport.recv()
            except Exception:
                if getattr(session, "closed", False):
                    break
                raise
            if frame is None:
                break
            session.receive(frame)
    finally:
        if own_bridge:
            queue.put_nowait(("close", (1000, "session close")))
            try:
                await asyncio.wait_for(sender, 1)
            except (asyncio.TimeoutError, asyncio.CancelledError):
                sender.cancel()
                with suppress(asyncio.CancelledError):
                    await sender
            except Exception:
                pass
        else:
            sender.cancel()
            with suppress(asyncio.CancelledError):
                await sender
        if own_bridge:
            session.transport = previous


class Transport(Protocol):
    def send(self, frame: dict[str, Any]) -> None: ...

    def close(self, code: int = 1000, reason: str = "") -> None: ...


class AsyncTransport(Protocol):
    async def send(self, frame: dict[str, Any]) -> None: ...

    async def recv(self) -> Any: ...

    async def close(self, code: int = 1000, reason: str = "") -> None: ...


class WebsocketsTransport:
    """Synchronous `websockets` transport.

    Requires the optional `websockets` package. Run a receive loop in a thread:

        transport = WebsocketsTransport(url, headers={...})
        session = RealtimeSession(transport=transport)
        while True:
            session.receive(transport.recv())
    """

    def __init__(self, url: str, *, headers: dict[str, str] | None = None):
        try:
            from websockets.sync.client import connect
        except ImportError as error:  # pragma: no cover - optional dependency
            raise RuntimeError("WebsocketsTransport requires the websockets package") from error
        self._connection = connect(url, additional_headers=headers or {})
        self._closed = False

    def send(self, frame: dict[str, Any]) -> None:
        if self._closed:
            raise RuntimeError("transport is closed")
        self._connection.send(json.dumps(frame, separators=(",", ":")))

    def recv(self) -> Any:
        return json.loads(self._connection.recv())

    def close(self, code: int = 1000, reason: str = "") -> None:
        if self._closed:
            return
        self._closed = True
        self._connection.close(code, reason)


class AsyncWebsocketsTransport:
    """Asyncio `websockets` transport using ``websockets.asyncio.client``.

    Requires the optional ``websockets`` package. Create it, ``await connect()``, and
    pass it to :func:`run_async_transport`:

        transport = AsyncWebsocketsTransport(url, headers={...})
        await transport.connect()
        session = RealtimeSession(topics=[...])
        await run_async_transport(session, transport)

    ``recv()`` returns the raw text frame so the session can enforce its
    ``maxFrameBytes`` and ``maxJsonDepth`` limits before parsing.
    """

    def __init__(self, url: str, *, headers: dict[str, str] | None = None):
        self._url = url
        self._headers = headers or {}
        self._connection: Any = None
        self._closed = False

    async def connect(self) -> "AsyncWebsocketsTransport":
        try:
            from websockets.asyncio.client import connect
        except ImportError as error:  # pragma: no cover - optional dependency
            raise RuntimeError(
                "AsyncWebsocketsTransport requires the websockets package"
            ) from error
        self._connection = await connect(self._url, additional_headers=self._headers)
        self._closed = False
        return self

    async def send(self, frame: dict[str, Any]) -> None:
        if self._closed or self._connection is None:
            raise RuntimeError("transport is not connected")
        await self._connection.send(json.dumps(frame, separators=(",", ":")))

    async def recv(self) -> Any:
        if self._connection is None:
            raise RuntimeError("transport is not connected")
        return await self._connection.recv()

    async def close(self, code: int = 1000, reason: str = "") -> None:
        if self._closed:
            return
        self._closed = True
        if self._connection is not None:
            await self._connection.close(code, reason)
