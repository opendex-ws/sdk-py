from __future__ import annotations

import sys
import unittest
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from opendex.realtime import (  # noqa: E402
    Handle,
    RealtimeSession,
    subscribe_watchlist_wallets,
)


class FakeTokenProvider:
    def __init__(self, *tokens: str | None):
        self.tokens = list(tokens)
        self.contexts: list[dict[str, Any]] = []
        self.calls = 0

    def get_token(self, context: dict[str, Any]) -> str | None:
        self.contexts.append(context)
        index = min(self.calls, len(self.tokens) - 1)
        self.calls += 1
        return self.tokens[index]


class TokenProviderTests(unittest.TestCase):
    def test_provider_auths_on_connect_and_reenables_auth_topics(self) -> None:
        provider = FakeTokenProvider("token-1", "token-2")
        session = RealtimeSession(
            topics=[{"name": "watchlist:wallets", "auth": "required"}],
            rules=[],
            token_provider=provider,
            config={"reconnectDelayMs": 0},
        )
        session.connect()
        self.assertEqual(provider.calls, 1)
        self.assertEqual(provider.contexts[0], {"reason": "connect"})
        self.assertEqual(session.sent[0], {"type": "auth", "token": "token-1"})
        self.assertEqual(session.auth_state, "authenticating")

        session.receive({"type": "auth_success", "userId": "u1"})
        handle: Handle = subscribe_watchlist_wallets(session)
        self.assertEqual(handle.status, "pending")
        self.assertIsNone(handle.error)
        subscribe_frame = session.sent[1]
        self.assertEqual(subscribe_frame["type"], "subscribe")
        self.assertEqual(subscribe_frame["topic"], "watchlist:wallets")

        session.receive(
            {
                "type": "subscribed",
                "topic": "watchlist:wallets",
                "subId": "s1",
                "requestId": subscribe_frame["requestId"],
            }
        )
        self.assertEqual(handle.status, "ready")

        session.transport_close(1006, "network")
        session.advance_time(0)
        self.assertEqual(provider.calls, 2)
        self.assertEqual(
            provider.contexts[1], {"reason": "reconnect"}
        )
        self.assertEqual(session.sent[2], {"type": "auth", "token": "token-2"})
        self.assertEqual(session.sent[3]["type"], "subscribe")

    def test_provider_without_token_skips_auth(self) -> None:
        provider = FakeTokenProvider(None)
        session = RealtimeSession(
            topics=[{"name": "peg-prices", "auth": "none"}],
            rules=[],
            token_provider=provider,
        )
        session.connect()
        self.assertEqual(provider.calls, 1)
        self.assertEqual(session.sent, [])
        self.assertEqual(session.auth_state, "anonymous")

    def test_no_provider_keeps_anonymous_connect(self) -> None:
        session = RealtimeSession(topics=[], rules=[])
        session.connect()
        self.assertEqual(session.sent, [])


if __name__ == "__main__":
    unittest.main()
