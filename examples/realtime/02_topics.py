"""Generated helpers for standard and non-standard topics.

Run:

    PYTHONPATH=sdks/python python3 \
        sdks/python/examples/realtime/02_topics.py
"""

from __future__ import annotations

from opendex.realtime import (
    RealtimeSession,
    subscribe_page_terminal,
    subscribe_token_candle,
    subscribe_token_swaps,
    subscribe_watchlist_wallets,
    subscribe_watchlist_wallets_id,
)

session = RealtimeSession(rules=[])
session.connect()

address = "So11111111111111111111111111111111111111112"

items = []

candles = subscribe_token_candle(
    session,
    {"chain": "SOL", "address": address, "timeframe": "1m", "mode": "price"},
)
items.append(("candles", candles, session.sent[-1]))

swaps = subscribe_token_swaps(
    session,
    {"chain": "SOL", "address": address},
    {"side": "BUY", "minUsd": "100"},
)
items.append(("swaps", swaps, session.sent[-1]))

terminal = subscribe_page_terminal(
    session,
    {"chain": "SOL", "address": address},
    {"sources": {"calls": {}, "swaps": {}}},
)
items.append(("terminal", terminal, session.sent[-1]))

wallets = subscribe_watchlist_wallets(session, {"endCursor": "cursor-1"})
items.append(("wallets", wallets, session.sent[-1]))

wallet_source = subscribe_watchlist_wallets_id(session, {"id": "u1"})
items.append(("wallet_source", wallet_source, session.sent[-1]))

for name, handle, frame in items:
    print(name, "topic=", frame["topic"], "params=", frame["params"])
    print(name, "keyParams=", handle.key_params)

session.close()
