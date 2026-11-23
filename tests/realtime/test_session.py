from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import RealtimeSession  # noqa: E402


class SessionTests(unittest.TestCase):
    def test_protocol_fingerprint(self) -> None:
        session = RealtimeSession(topics=[], rules=[])
        diagnostics = session.diagnostics()
        self.assertEqual(diagnostics["protocolVersion"], "0.1.0")
        self.assertEqual(len(diagnostics["protocolFingerprint"]), 16)

    def test_update_source(self) -> None:
        session = RealtimeSession(
            topics=[{"name": "page:bots", "auth": "none"}],
            rules=[],
        )
        session.connect()
        handle = session.subscribe({"id": "bots", "topic": "page:bots"})
        subscribe = session.sent[0]
        session.receive(
            {
                "type": "subscribed",
                "topic": "page:bots",
                "subId": "s1",
                "requestId": subscribe["requestId"],
            }
        )
        self.assertEqual(handle.status, "ready")

        handle.update_source("activeTrades", {"cursor": "c1"})
        update = session.sent[1]
        self.assertEqual(update["type"], "update_source")
        self.assertEqual(update["subId"], "s1")
        self.assertEqual(update["source"], "activeTrades")
        self.assertEqual(update["params"], {"cursor": "c1"})

        session.receive(
            {
                "type": "source_updated",
                "subId": "s1",
                "source": "activeTrades",
                "state": {"cursor": "c1", "items": []},
                "requestId": update["requestId"],
            }
        )
        self.assertEqual(
            handle.entry.source_states["activeTrades"], {"cursor": "c1", "items": []}
        )
        self.assertEqual(handle.source_state("activeTrades"), {"cursor": "c1", "items": []})

    def test_auth_owned_system_subscription_receives_events(self) -> None:
        session = RealtimeSession(
            topics=[{"name": "user:u1", "auth": "required", "authOwned": True}],
            rules=[],
        )
        session.connect()
        session.auth("token")
        session.receive({"type": "auth_success", "userId": "u1"})
        session.receive({"type": "subscribed", "topic": "user:u1", "subId": "s-user"})
        self.assertEqual(len(session.system_subscriptions), 1)
        events = []
        session.system_subscriptions[0]["handlers"].append(events.append)
        session.receive(
            {
                "type": "USER_TRADE_UPDATE",
                "topic": "user:u1",
                "event": "USER_TRADE_UPDATE",
                "data": {"id": "trade-1"},
            }
        )
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["data"], {"id": "trade-1"})

    def test_snapshot_coalescing(self) -> None:
        rule = {
            "id": "test_snapshot",
            "version": 1,
            "topics": ["test:snapshot"],
            "identity": [],
            "auth": "none",
            "delivery": {
                "default": "ordered",
                "events": {"SNAPSHOT": {"kind": "snapshot", "key": "state"}},
                "batchWindowMs": 100,
            },
            "state": {"kind": "single"},
            "events": [{"event": "SNAPSHOT", "op": "replace", "value": "$.data"}],
            "resync": {"strategy": "none"},
        }
        session = RealtimeSession(
            topics=[{"name": "test:snapshot", "auth": "none"}],
            rules=[rule],
        )
        session.connect()
        handle = session.subscribe({"id": "snap", "topic": "test:snapshot"})
        session.receive(
            {
                "type": "subscribed",
                "topic": "test:snapshot",
                "subId": "s1",
                "requestId": session.sent[0]["requestId"],
            }
        )
        session.receive({"type": "SNAPSHOT", "topic": "test:snapshot", "event": "SNAPSHOT", "data": 1})
        session.receive({"type": "SNAPSHOT", "topic": "test:snapshot", "event": "SNAPSHOT", "data": 2})
        self.assertEqual(len(handle.events), 0)
        session.advance_time(100)
        self.assertEqual(handle.snapshot(), 2)
        self.assertEqual(len(handle.events), 1)


if __name__ == "__main__":
    unittest.main()
