"""Basic offline example.

Run:

    PYTHONPATH=sdks/python python3 \
        sdks/python/examples/realtime/01_basic.py
"""

from __future__ import annotations

from opendex.realtime import RealtimeSession, standard_rules, subscribe_peg_prices

session = RealtimeSession(rules=standard_rules())
session.connect()

peg = subscribe_peg_prices(session)
subscribe = session.sent[-1]
session.receive(
    {
        "type": "subscribed",
        "topic": "peg-prices",
        "subId": "peg-1",
        "requestId": subscribe["requestId"],
    }
)
assert peg.status == "ready"


def on_event(event: dict) -> None:
    prices = event["data"].get("prices", {})
    print("SOL", prices.get("SOL", {}).get("priceUsdStr"))
    print("RH", prices.get("RH", {}).get("priceUsdStr"))


peg.on_event(on_event)
session.receive(
    {
        "type": "PEG_PRICES",
        "topic": "peg-prices",
        "event": "PEG_PRICES",
        "data": {
            "prices": {
                "SOL": {"priceUsd": 123.45, "priceUsdStr": "123.45"},
                "RH": {"priceUsd": 1.01, "priceUsdStr": "1.01"},
            }
        },
    }
)

print("managed state", peg.canonical_snapshot())
print("diagnostics", session.diagnostics())
session.close()
