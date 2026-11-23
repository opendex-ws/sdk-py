from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import RealtimeSession, standard_rules  # noqa: E402


class AutoRuleTests(unittest.TestCase):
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

    def test_single_rule_keeps_latest_snapshot(self) -> None:
        session = RealtimeSession(rules=standard_rules())
        session.connect()
        handle = session.subscribe({"id": "stats", "topic": "scanner:stats"})
        self.acknowledge(session)
        session.receive(
            {
                "type": "SCANNER_OVERVIEW",
                "topic": "scanner:stats",
                "event": "SCANNER_OVERVIEW",
                "data": {"total": {"volumeUsd": 10}},
            }
        )
        session.flush_all()
        self.assertEqual(handle.snapshot(), {"total": {"volumeUsd": 10}})

    def test_page_rule_upserts_updates(self) -> None:
        session = RealtimeSession(rules=standard_rules())
        session.connect()
        session.auth("token")
        session.receive({"type": "auth_success", "userId": "u1"})
        handle = session.subscribe(
            {
                "id": "trades",
                "topic": "trades:active",
                "keyParams": {"scope": "active"},
            }
        )
        self.acknowledge(session)
        session.receive(
            {
                "type": "USER_TRADES",
                "topic": "trades:active",
                "event": "USER_TRADES",
                "data": {
                    "trades": [{"id": "t1", "status": "PENDING"}],
                    "cursor": "c1",
                    "nextCursor": "c2",
                },
            }
        )
        session.receive(
            {
                "type": "USER_TRADES_UPDATE",
                "topic": "trades:active",
                "event": "USER_TRADES_UPDATE",
                "data": {"trades": [{"id": "t2", "status": "ACTIVE"}]},
            }
        )
        session.flush_all()
        self.assertEqual(
            handle.snapshot(),
            {
                "rows": [
                    {"id": "t2", "status": "ACTIVE"},
                    {"id": "t1", "status": "PENDING"},
                ],
                "cursor": "c1",
                "nextCursor": "c2",
                "prevCursor": None,
            },
        )

    def test_page_metadata_patch_keeps_rows(self) -> None:
        session = RealtimeSession(rules=standard_rules())
        session.connect()
        handle = session.subscribe(
            {
                "id": "holders",
                "topic": "token:SOL:pair:holders",
                "keyParams": {"chain": "SOL", "address": "pair"},
            }
        )
        self.acknowledge(session)
        session.receive(
            {
                "type": "TOKEN_HOLDERS",
                "topic": "token:SOL:pair:holders",
                "event": "TOKEN_HOLDERS",
                "data": {
                    "holders": [{"address": "h1", "balanceToken": 1}],
                    "cursor": "c1",
                    "nextCursor": "c2",
                },
            }
        )
        session.receive(
            {
                "type": "TOKEN_HOLDERS_CHANGE",
                "topic": "token:SOL:pair:holders",
                "event": "TOKEN_HOLDERS_CHANGE",
                "data": {
                    "holders": {"holderCount": 10},
                    "distribution": {"top10Pct": 50},
                },
            }
        )
        session.flush_all()
        self.assertEqual(
            handle.snapshot(),
            {
                "rows": [{"address": "h1", "balanceToken": 1}],
                "cursor": "c1",
                "nextCursor": "c2",
                "prevCursor": None,
                "holderCount": 10,
                "top10Pct": 50,
            },
        )


if __name__ == "__main__":
    unittest.main()
