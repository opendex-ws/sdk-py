from __future__ import annotations

import asyncio
import os
import sys
import unittest
from contextlib import suppress
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import (  # noqa: E402
    AsyncWebsocketsTransport,
    RealtimeSession,
    run_async_transport,
    standard_rules,
    subscribe_peg_prices,
)

URL = os.environ.get("OPENDEX_WS_URL")
TOKEN = os.environ.get("OPENDEX_WS_TOKEN")


@unittest.skipUnless(URL, "OPENDEX_WS_URL is not set")
class LiveSmokeTests(unittest.IsolatedAsyncioTestCase):
    async def test_live_peg_prices(self) -> None:
        transport = AsyncWebsocketsTransport(URL)
        try:
            await transport.connect()
        except RuntimeError as error:  # websockets optional dependency missing
            self.skipTest(str(error))

        session = RealtimeSession(
            topics=[{"name": "peg-prices", "auth": "none"}],
            rules=standard_rules(),
        )
        runner = asyncio.create_task(run_async_transport(session, transport))
        await asyncio.sleep(0)
        try:
            session.connect()
            if TOKEN:
                session.auth(TOKEN)
            handle = subscribe_peg_prices(session)
            received = asyncio.Event()

            def on_event(event: dict) -> None:
                if event.get("topic") == "peg-prices":
                    received.set()

            handle.on_event(on_event)
            await asyncio.wait_for(received.wait(), 10)
            session.ping()
            await asyncio.sleep(0.1)
        finally:
            session.close()
            try:
                await asyncio.wait_for(runner, 5)
            except (asyncio.TimeoutError, asyncio.CancelledError):
                runner.cancel()
                with suppress(asyncio.CancelledError):
                    await runner


if __name__ == "__main__":
    unittest.main()
