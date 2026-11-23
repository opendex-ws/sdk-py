from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import Entry, RealtimeSession, standard_rules  # noqa: E402
from opendex.realtime.runtime import empty_state  # noqa: E402


class RuleTests(unittest.TestCase):
    def make_entry(self, topic: str) -> Entry:
        session = RealtimeSession(rules=standard_rules())
        rule = session.rule_for(topic)
        self.assertIsNotNone(rule, f"no rule for {topic}")
        entry = Entry(
            key=topic,
            topic=topic,
            key_params={},
            params={},
            descriptor={},
            rule=rule,
            state=empty_state(rule["state"]["kind"]),
        )
        entry.session = session
        return entry

    def apply(self, entry: Entry, frame: dict) -> None:
        entry.session.apply_rule(entry, frame)

    def test_peg_prices(self) -> None:
        entry = self.make_entry("peg-prices")
        self.apply(entry, {"event": "PEG_PRICES", "data": {"prices": {"SOL": "150.00"}}})
        self.assertEqual(entry.state, {"SOL": "150.00"})

    def test_scanner_snapshot_and_update(self) -> None:
        entry = self.make_entry("scanner:tokens")
        self.apply(
            entry,
            {
                "event": "SCANNER_TOKENS",
                "data": {
                    "tokens": [
                        {"chain": "SOL", "pairAddress": "A", "volume": "1"},
                        {"chain": "SOL", "pairAddress": "B", "volume": "2"},
                    ],
                    "cursor": "c1",
                    "nextCursor": "c2",
                },
            },
        )
        self.assertEqual(len(entry.state["rows"]), 2)
        self.assertEqual(entry.state["cursor"], "c1")
        self.apply(
            entry,
            {
                "event": "SCANNER_UPDATE",
                "data": {"tokens": [{"chain": "SOL", "pairAddress": "B", "volume": "20"}]},
            },
        )
        self.assertEqual(entry.state["rows"][1]["volume"], "20")

    def test_candles_sort_and_correct(self) -> None:
        entry = self.make_entry("token:SOL:abc:candle:1m:price")
        self.apply(
            entry,
            {
                "event": "TOKEN_CANDLE",
                "data": {
                    "candles": [
                        {"time": 3, "open": "3", "high": "3", "low": "3", "close": "3"},
                        {"time": 1, "open": "1", "high": "1", "low": "1", "close": "1"},
                    ]
                },
            },
        )
        self.assertEqual([row["time"] for row in entry.state], [1, 3])
        self.apply(
            entry,
            {
                "event": "TOKEN_CANDLE",
                "data": {"candles": [{"time": 1, "open": "1", "high": "2", "low": "1", "close": "2"}]},
            },
        )
        self.assertEqual(len(entry.state), 2)
        self.assertEqual(entry.state[0]["close"], "2")

    def test_swaps_prepend_and_dedupe(self) -> None:
        entry = self.make_entry("token:SOL:abc:swaps")
        self.apply(entry, {"event": "TOKEN_SWAPS", "data": [{"id": "a"}, {"id": "b"}]})
        self.assertEqual([row["id"] for row in entry.state], ["a", "b"])
        self.apply(entry, {"event": "TOKEN_SWAPS", "data": [{"id": "b"}, {"id": "c"}]})
        self.assertEqual([row["id"] for row in entry.state], ["b", "c", "a"])

    def test_watchlist_upsert(self) -> None:
        entry = self.make_entry("watchlist:callers")
        self.apply(
            entry,
            {"event": "WATCHLIST_FEED", "data": {"items": [{"id": "one"}, {"id": "two"}]}},
        )
        self.apply(entry, {"event": "WATCHLIST_UPDATE", "data": {"id": "two", "value": 20}})
        self.assertEqual(entry.state[1], {"id": "two", "value": 20})

    def test_canonical_collection_state(self) -> None:
        entry = self.make_entry("watchlist:callers")
        entry.state = [{"id": "z"}, {"id": "a"}]
        self.assertEqual(
            entry.session.canonical_state(entry),
            [{"id": "a"}, {"id": "z"}],
        )


if __name__ == "__main__":
    unittest.main()
