from __future__ import annotations

import random
import unittest

from opendex.realtime import RealtimeSession, standard_rules


class FuzzFrameTests(unittest.TestCase):
    def test_random_frames_do_not_raise(self) -> None:
        rng = random.Random(7)
        session = RealtimeSession(rules=standard_rules())
        session.connect()

        for index in range(2000):
            kind = index % 5
            if kind == 0:
                frame = {"type": "ping", "nested": {"value": rng.random(), "list": [index, None]}}
            elif kind == 1:
                frame = {
                    "type": "SCANNER_UPDATE",
                    "topic": "scanner:tokens",
                    "event": "SCANNER_UPDATE",
                    "data": {"tokens": []},
                }
            elif kind == 2:
                frame = {"type": "unknown", "topic": "scanner:tokens", "data": "x"}
            elif kind == 3:
                frame = {"type": 42, "topic": None}
            else:
                frame = {"topic": "scanner:tokens", "event": "TOKEN_SWAPS", "data": [index]}

            session.receive(frame)
            session.flush_all()

        self.assertIsInstance(session.diagnostics(), dict)
        session.close()


if __name__ == "__main__":
    unittest.main()
