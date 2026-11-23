"""Fetch a REST snapshot, subscribe, and reduce live events on top of it.

Run:

    PYTHONPATH=sdks/python python3 \
        sdks/python/examples/realtime/05_bootstrap.py
"""

from __future__ import annotations

from opendex.realtime import RealtimeSession, bootstrap_token_swaps, standard_rules

address = "So11111111111111111111111111111111111111112"


def fetch_snapshot(operation_id, snapshot_params, context):
    print("fetching", operation_id, snapshot_params, context["reason"])
    # Replace this with the generated REST client. The token_swaps rule maps
    # the `{swaps}` response through its snapshotSelect.
    return {
        "swaps": [{"id": "snapshot-1"}, {"id": "snapshot-2"}],
        "nextCursor": "cursor-1",
    }


session = RealtimeSession(
    topics=[
        {"name": f"token:SOL:{address}:swaps", "auth": "none"},
    ],
    rules=standard_rules(),
    # One REST fetch for every snapshot-backed topic. Per-call `fetch` can
    # override this when a topic needs a different client.
    snapshot_provider=fetch_snapshot,
)
session.connect()

swaps = bootstrap_token_swaps(
    session,
    {"chain": "SOL", "address": address},
    {"side": "BUY", "minUsd": "100"},
)

# The handle stays pending while the fetch runs. Acknowledge the subscribe and
# deliver one live event; bootstrap buffers it and replays it after the seed.
subscribe = session.sent[-1]
session.receive(
    {
        "type": "subscribed",
        "topic": subscribe["topic"],
        "subId": "swaps-1",
        "requestId": subscribe["requestId"],
    }
)
session.receive(
    {
        "type": "TOKEN_SWAPS",
        "topic": f"token:SOL:{address}:swaps",
        "event": "TOKEN_SWAPS",
        "data": [{"id": "live-1"}],
    }
)
session.flush_all()

print("status", swaps.status)
print("seeded + live", swaps.snapshot())
print("canonical", swaps.canonical_snapshot())
session.close()
