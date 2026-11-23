from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import Entry, RealtimeSession  # noqa: E402
from opendex.realtime.runtime import empty_state  # noqa: E402


COLLECTION_RULE = {
    "id": "test_collection",
    "version": 1,
    "topics": ["test:collection"],
    "identity": [],
    "auth": "none",
    "delivery": {"default": "ordered", "batchWindowMs": 0},
    "state": {"kind": "collection", "key": "id", "rows": "$.data.rows"},
    "events": [
        {"event": "REPLACE", "op": "replace", "rows": "$.data.rows"},
        {"event": "UPSERT", "op": "upsert", "rows": "$.data.rows"},
        {"event": "INSERT", "op": "insert", "rows": "$.data.rows"},
        {"event": "REMOVE", "op": "remove", "rows": "$.data.rows"},
        {"event": "PATCH", "op": "patch", "rows": "$.data.rows"},
    ],
    "resync": {"strategy": "none"},
}

COUNTER_RULE = {
    "id": "test_counter",
    "version": 1,
    "topics": ["test:counter"],
    "identity": [],
    "auth": "none",
    "delivery": {"default": "ordered", "batchWindowMs": 0},
    "state": {"kind": "counter"},
    "events": [
        {"event": "SET", "op": "replace", "value": "$.data"},
        {"event": "INC", "op": "increment", "value": "$.data"},
    ],
    "resync": {"strategy": "none"},
}


class ReducerPrimitiveTests(unittest.TestCase):
    def entry(self, rule: dict) -> Entry:
        session = RealtimeSession(rules=[rule], topics=[])
        entry = Entry(
            key=rule["id"],
            topic=rule["topics"][0],
            key_params={},
            params={},
            descriptor={},
            rule=rule,
            state=empty_state(rule["state"]["kind"]),
        )
        entry.session = session
        return entry

    def test_collection_primitives(self) -> None:
        entry = self.entry(COLLECTION_RULE)
        entry.session.apply_rule(entry, {"event": "REPLACE", "data": {"rows": [{"id": "a", "v": 1}]}})
        entry.session.apply_rule(entry, {"event": "UPSERT", "data": {"rows": [{"id": "a", "v": 2}]}})
        self.assertEqual(entry.state[0]["v"], 2)
        entry.session.apply_rule(entry, {"event": "INSERT", "data": {"rows": [{"id": "b"}, {"id": "a"}]}})
        self.assertEqual([row["id"] for row in entry.state], ["b", "a"])
        entry.session.apply_rule(entry, {"event": "PATCH", "data": {"rows": [{"id": "b", "v": 9}]}})
        self.assertEqual(entry.state[0]["v"], 9)
        entry.session.apply_rule(entry, {"event": "REMOVE", "data": {"rows": [{"id": "b"}]}})
        self.assertEqual([row["id"] for row in entry.state], ["a"])

    def test_counter_increment(self) -> None:
        entry = self.entry(COUNTER_RULE)
        entry.session.apply_rule(entry, {"event": "SET", "data": {"trades": 1, "label": "x"}})
        self.assertEqual(entry.state, {"trades": 1, "label": "x"})
        entry.session.apply_rule(entry, {"event": "INC", "data": {"trades": 2, "label": "y"}})
        self.assertEqual(entry.state, {"trades": 3, "label": "y"})


if __name__ == "__main__":
    unittest.main()
