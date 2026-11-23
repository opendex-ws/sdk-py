from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import DEFAULTS, RealtimeSession  # noqa: E402


class SecurityTests(unittest.TestCase):
    def test_limits_have_production_defaults(self) -> None:
        self.assertEqual(DEFAULTS["maxFrameBytes"], 8 * 1024 * 1024)
        self.assertEqual(DEFAULTS["maxJsonDepth"], 64)

    def test_oversized_text_frame(self) -> None:
        session = RealtimeSession(
            rules=[], topics=[], config={"maxFrameBytes": 100}
        )
        session.receive("x" * 101)
        self.assertEqual(session.protocol[-1]["type"], "frame-too-large")
        self.assertEqual(session.protocol[-1]["bytes"], 101)
        self.assertEqual(session.protocol[-1]["limit"], 100)

    def test_oversized_object_frame(self) -> None:
        session = RealtimeSession(
            rules=[], topics=[], config={"maxFrameBytes": 100}
        )
        session.receive({"type": "ping", "padding": "x" * 200})
        self.assertEqual(session.protocol[-1]["type"], "frame-too-large")

    def test_deeply_nested_text_frame(self) -> None:
        session = RealtimeSession(
            rules=[], topics=[], config={"maxJsonDepth": 4}
        )
        session.receive(json.dumps({"a": {"b": {"c": {"d": {"e": 1}}}}}))
        self.assertEqual(session.protocol[-1]["type"], "frame-too-deep")
        self.assertEqual(session.protocol[-1]["depth"], 5)
        self.assertEqual(session.protocol[-1]["limit"], 4)

    def test_deeply_nested_object_frame_does_not_recurse(self) -> None:
        value: dict = {}
        current = value
        for _ in range(100):
            child: dict = {}
            current["child"] = child
            current = child
        session = RealtimeSession(
            rules=[], topics=[], config={"maxJsonDepth": 8}
        )
        session.receive(value)
        self.assertEqual(session.protocol[-1]["type"], "frame-too-deep")

    def test_extremely_deep_text_frame_does_not_crash(self) -> None:
        session = RealtimeSession(
            rules=[], topics=[], config={"maxJsonDepth": 64}
        )
        session.receive("[" * 2000 + "0" + "]" * 2000)
        self.assertEqual(session.protocol[-1]["type"], "frame-too-deep")


if __name__ == "__main__":
    unittest.main()
