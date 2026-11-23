from __future__ import annotations

import asyncio
import sys
import unittest
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import RealtimeSession, run_async_transport  # noqa: E402


class FakeAsyncTransport:
    def __init__(self) -> None:
        self.queue: asyncio.Queue[Any] = asyncio.Queue()
        self.sent: list[dict[str, Any]] = []
        self.closed: tuple[int, str] | None = None

    async def connect(self) -> "FakeAsyncTransport":
        return self

    async def send(self, frame: dict[str, Any]) -> None:
        self.sent.append(frame)

    async def recv(self) -> Any:
        return await self.queue.get()

    async def close(self, code: int = 1000, reason: str = "") -> None:
        self.closed = (code, reason)


class AsyncTransportTests(unittest.IsolatedAsyncioTestCase):
    async def test_run_async_transport_drives_session_and_outbound(self) -> None:
        transport = FakeAsyncTransport()
        session = RealtimeSession(
            topics=[{"name": "peg-prices", "auth": "none"}], rules=[]
        )
        runner = asyncio.create_task(run_async_transport(session, transport))
        await asyncio.sleep(0)
        session.connect()
        handle = session.subscribe({"id": "peg", "topic": "peg-prices"})
        await asyncio.sleep(0)
        self.assertEqual(len(transport.sent), 1)
        subscribe = transport.sent[0]
        self.assertEqual(subscribe["type"], "subscribe")

        await transport.queue.put(
            {
                "type": "subscribed",
                "topic": "peg-prices",
                "subId": "s1",
                "requestId": subscribe["requestId"],
            }
        )
        await transport.queue.put(
            {
                "type": "PEG_PRICES",
                "topic": "peg-prices",
                "event": "PEG_PRICES",
                "data": {"prices": {"SOL": "150.00"}},
            }
        )
        await transport.queue.put(None)
        await asyncio.wait_for(runner, 2)

        self.assertEqual(handle.status, "ready")
        self.assertEqual(len(handle.events), 1)
        self.assertEqual(handle.events[0]["data"]["prices"]["SOL"], "150.00")

    async def test_close_is_forwarded_to_async_transport(self) -> None:
        transport = FakeAsyncTransport()
        session = RealtimeSession(topics=[], rules=[])
        runner = asyncio.create_task(run_async_transport(session, transport))
        await asyncio.sleep(0)
        session.close()
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        self.assertEqual(transport.closed, (1000, "session close"))
        self.assertFalse(runner.done())
        session.receive(None)  # closed sessions ignore frames
        runner.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await runner


if __name__ == "__main__":
    unittest.main()
