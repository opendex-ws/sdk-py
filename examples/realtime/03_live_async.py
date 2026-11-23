"""Live async example.

Run:

    pip install -e 'sdks/python[websockets]'
    OPENDEX_WS_URL=wss://... OPENDEX_WS_TOKEN=... \
        PYTHONPATH=sdks/python python3 \
        sdks/python/examples/realtime/03_live_async.py
"""

from __future__ import annotations

import asyncio
import os
import time
from typing import Any

from opendex.realtime import (
    AsyncWebsocketsTransport,
    Handle,
    RealtimeSession,
    subscribe_scanner_tokens,
    subscribe_token_candle,
    subscribe_token_swaps,
    run_async_transport,
)


class TokenStore:
    def get_token(self, context: dict[str, Any]) -> str | None:
        print("token requested for", context.get("reason"))
        return os.environ.get("OPENDEX_WS_TOKEN")


async def wait_ready(handle: Handle[Any], timeout: float = 10.0) -> None:
    deadline = time.monotonic() + timeout
    while handle.status == "pending" and time.monotonic() < deadline:
        await asyncio.sleep(0.01)
    if handle.status != "ready":
        raise RuntimeError(f"{handle.topic}: {handle.status} {handle.error}")


async def main(url: str) -> None:
    transport = AsyncWebsocketsTransport(url)
    await transport.connect()

    session = RealtimeSession(
        token_provider=TokenStore(),
        config={
            "maxQueuedEvents": 2_000,
            "maxFrameBytes": 8 * 1024 * 1024,
            "maxJsonDepth": 64,
        },
    )
    session.on_protocol_event(
        lambda event: print("protocol", event.get("type"), event.get("reason"))
    )

    runner = asyncio.create_task(run_async_transport(session, transport))
    try:
        session.connect()
        await asyncio.sleep(0)

        scanner = subscribe_scanner_tokens(
            session, {"view": "new", "timeFrame": "1H"}
        )
        await wait_ready(scanner)
        scanner.on_event(
            lambda event: print(
                "scanner",
                event["event"],
                len(event["data"].get("tokens", [])),
                "rows",
            )
        )

        address = "So11111111111111111111111111111111111111112"
        candles = subscribe_token_candle(
            session,
            {
                "chain": "SOL",
                "address": address,
                "timeframe": "1m",
                "mode": "price",
            },
        )
        await wait_ready(candles)
        candles.on_event(
            lambda event: print("candles", len(event["data"].get("candles", [])))
        )

        swaps = subscribe_token_swaps(
            session,
            {"chain": "SOL", "address": address},
            {"side": "BUY", "minUsd": "100"},
        )
        await wait_ready(swaps)
        swaps.on_event(
            lambda event: print("swaps", len(event["data"]), "rows")
        )

        await asyncio.sleep(10)
    finally:
        session.close()
        runner.cancel()
        await asyncio.gather(runner, return_exceptions=True)


if __name__ == "__main__":
    websocket_url = os.environ.get("OPENDEX_WS_URL")
    if websocket_url:
        asyncio.run(main(websocket_url))
    else:
        print("Set OPENDEX_WS_URL to run the live async example.")
