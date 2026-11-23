from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import (  # noqa: E402
    RealtimeSession,
    bootstrap_token_swaps,
    standard_rules,
)

ADDRESS = "So11111111111111111111111111111111111111112"


class BootstrapTests(unittest.TestCase):
    def make_session(self, topic: str) -> RealtimeSession:
        return RealtimeSession(
            topics=[{"name": topic, "auth": "none"}],
            rules=standard_rules(),
        )

    def acknowledge(self, session: RealtimeSession, sub_id: str = "s-1") -> None:
        frame = session.sent[-1]
        session.receive(
            {
                "type": "subscribed",
                "topic": frame["topic"],
                "subId": sub_id,
                "requestId": frame["requestId"],
            }
        )

    def test_subscribe_with_snapshot_seeds_and_replays(self) -> None:
        topic = f"token:SOL:{ADDRESS}:swaps"
        session = self.make_session(topic)
        calls: list[dict] = []

        def fetch(operation_id, params, context):
            calls.append(
                {"operation_id": operation_id, "reason": context.get("reason")}
            )
            return {"swaps": [{"id": "snap-1"}], "nextCursor": "n1"}

        handle = session.subscribe_with_snapshot(
            {
                "id": session.next_handle_id(topic),
                "topic": topic,
                "keyParams": {"chain": "SOL", "address": ADDRESS},
                "params": {},
            },
            fetch,
        )
        self.acknowledge(session)
        session.receive(
            {
                "type": "TOKEN_SWAPS",
                "topic": topic,
                "event": "TOKEN_SWAPS",
                "data": [{"id": "live-1"}],
            }
        )
        session.flush_all()

        self.assertEqual(handle.status, "ready")
        self.assertEqual(
            calls, [{"operation_id": "token_swaps", "reason": "initial"}]
        )
        self.assertEqual(handle.snapshot(), [{"id": "live-1"}, {"id": "snap-1"}])
        self.assertTrue(
            any(
                event.get("type") == "bootstrap"
                and event.get("reason") == "initial"
                for event in session.protocol
            )
        )

    def test_subscribe_with_snapshot_failure_marks_handle(self) -> None:
        topic = f"token:SOL:{ADDRESS}:swaps"
        session = self.make_session(topic)

        def fetch(_operation_id, _params, _context):
            raise RuntimeError("rest unavailable")

        handle = session.subscribe_with_snapshot(
            {
                "id": session.next_handle_id(topic),
                "topic": topic,
                "keyParams": {"chain": "SOL", "address": ADDRESS},
                "params": {},
            },
            fetch,
            retries=0,
        )
        self.acknowledge(session)

        self.assertEqual(handle.status, "error")
        self.assertEqual(handle.error["code"], "SNAPSHOT_FAILED")
        self.assertTrue(
            any(
                event.get("type") == "bootstrap-failed"
                for event in session.protocol
            )
        )

    def test_subscribe_with_snapshot_uses_upsert_at_seed(self) -> None:
        topic = f"token:SOL:{ADDRESS}:candle:1m:price"
        session = self.make_session(topic)
        handle = session.subscribe_with_snapshot(
            {
                "id": session.next_handle_id(topic),
                "topic": topic,
                "keyParams": {
                    "chain": "SOL",
                    "address": ADDRESS,
                    "timeframe": "1m",
                    "mode": "price",
                },
                "params": {},
            },
            lambda _operation_id, _params, _context: {
                "candles": [{"time": 1, "close": 2}]
            },
        )
        self.acknowledge(session)
        session.receive(
            {
                "type": "TOKEN_CANDLE",
                "topic": topic,
                "event": "TOKEN_CANDLE",
                "data": {"candles": [{"time": 2, "close": 3}]},
            }
        )
        session.flush_all()

        self.assertEqual(
            handle.snapshot(),
            [{"time": 1, "close": 2}, {"time": 2, "close": 3}],
        )

    def test_generated_bootstrap_helper_defaults_to_session_provider(self) -> None:
        topic = f"token:SOL:{ADDRESS}:swaps"
        session = RealtimeSession(
            topics=[{"name": topic, "auth": "none"}],
            rules=standard_rules(),
            snapshot_provider=lambda _operation_id, _params, _context: {
                "swaps": [{"id": "snap-1"}]
            },
        )
        handle = bootstrap_token_swaps(
            session,
            {"chain": "SOL", "address": ADDRESS},
            {"side": "BUY"},
        )
        self.acknowledge(session)

        self.assertEqual(handle.status, "ready")
        self.assertEqual(handle.snapshot(), [{"id": "snap-1"}])
        self.assertEqual(handle.key_params["side"], "BUY")

    def test_reconnect_re_seeds_a_bootstrapped_subscription(self) -> None:
        topic = f"token:SOL:{ADDRESS}:swaps"
        session = RealtimeSession(
            topics=[{"name": topic, "auth": "none"}],
            rules=standard_rules(),
            config={"reconnectDelayMs": 0},
        )
        calls: list[str] = []

        def fetch(_operation_id, _params, context):
            calls.append(context["reason"])
            return {"swaps": [{"id": f"snap-{len(calls)}"}]}

        handle = bootstrap_token_swaps(
            session,
            {"chain": "SOL", "address": ADDRESS},
            {},
            fetch=fetch,
        )
        self.acknowledge(session)
        self.assertEqual(handle.status, "ready")
        self.assertEqual(calls, ["initial"])

        session.transport_close(1006, "network")
        session.advance_time(0)
        reconnect = session.sent[-1]
        session.receive(
            {
                "type": "subscribed",
                "topic": reconnect["topic"],
                "subId": "s-2",
                "requestId": reconnect["requestId"],
            }
        )

        self.assertEqual(calls, ["initial", "reconnect"])
        self.assertEqual(handle.snapshot(), [{"id": "snap-2"}])

    def test_subscribe_with_snapshot_requires_fetch(self) -> None:
        topic = f"token:SOL:{ADDRESS}:swaps"
        session = self.make_session(topic)
        with self.assertRaisesRegex(AssertionError, "snapshot fetch"):
            session.subscribe_with_snapshot(
                {
                    "id": session.next_handle_id(topic),
                    "topic": topic,
                    "keyParams": {"chain": "SOL", "address": ADDRESS},
                    "params": {},
                }
            )


if __name__ == "__main__":
    unittest.main()
