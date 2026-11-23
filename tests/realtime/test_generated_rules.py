from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import STANDARD_RULES  # noqa: E402


class GeneratedRuleTests(unittest.TestCase):
    def test_generated_rules_match_source(self) -> None:
        source = json.loads((ROOT / "ir" / "live-rules.json").read_text())
        self.assertEqual(STANDARD_RULES, source)


if __name__ == "__main__":
    unittest.main()
