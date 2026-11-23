from __future__ import annotations

import hashlib
import json
import os
import sys
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools" / "realtime-conformance" / "py"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import runner  # noqa: E402
from opendex.realtime import RealtimeSession  # noqa: E402
from opendex.realtime.runtime import canonical_json  # noqa: E402

FIXTURES = ROOT / "ir" / "conformance"


def normalize_event(event: dict[str, Any]) -> dict[str, Any]:
    """Keep the trace-comparable fields and match JS undefined-property omission."""
    return {
        key: event[key]
        for key in ("topic", "event", "eventType", "data", "meta")
        if event.get(key) is not None
    }


class ConformanceTests(unittest.TestCase):
    def test_all_fixtures(self) -> None:
        files = sorted(
            path
            for path in FIXTURES.glob("*.json")
            if path.name != "fixture.schema.json"
        )
        self.assertGreaterEqual(len(files), 10)
        traces: dict[str, str] = {}
        for path in files:
            fixture = json.loads(path.read_text())
            session = RealtimeSession(fixture)
            trace_events: dict[str, list[dict[str, Any]]] = {}

            original_subscribe = session.subscribe

            def subscribe(step: dict) -> Any:
                handle = original_subscribe(step)
                events: list[dict[str, Any]] = []
                trace_events[handle.id] = events
                handle.on_event(lambda event: events.append(normalize_event(event)))
                return handle

            session.subscribe = subscribe  # type: ignore[method-assign]
            session.connect()
            for index, step in enumerate(fixture["steps"]):
                try:
                    runner.run_step(session, step, index)
                except Exception as error:
                    raise AssertionError(
                        f"{fixture['name']} step {index + 1} ({step['action']}): {error}"
                    ) from error
            states = {
                handle_id: handle.canonical_snapshot()
                for handle_id, handle in session.handles.items()
            }
            trace = {"events": trace_events, "states": states}
            traces[fixture["name"]] = hashlib.sha256(
                canonical_json(trace).encode("utf-8")
            ).hexdigest()

        trace_directory = os.environ.get("REALTIME_TRACE_DIR")
        if trace_directory:
            directory = Path(trace_directory)
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "python.json").write_text(
                json.dumps({"fixtures": traces}, indent=2, sort_keys=True) + "\n"
            )


if __name__ == "__main__":
    unittest.main()
