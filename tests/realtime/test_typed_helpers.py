from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import opendex.realtime  # noqa: E402
import opendex.realtime as realtime_module  # noqa: E402
from opendex.realtime import (  # noqa: E402
    Handle,
    PegPricesData,
    PegPricesEvent,
    RealtimeSession,
    ScannerTokensData,
    ScannerUpdateData,
    TokenCandleData,
    TokenHoldersData,
    TokenSwapsData,
    WatchlistFeedData,
    standard_rules,
    subscribe_page_terminal,
    subscribe_peg_prices,
    subscribe_scanner_tokens,
    subscribe_token_candle,
    subscribe_token_candle_default,
    subscribe_token_holders,
    subscribe_token_swaps,
    subscribe_watchlist_all,
    subscribe_watchlist_wallets,
    subscribe_watchlist_wallets_id,
)


class TypedHelperTests(unittest.TestCase):
    def make_session(self, *topics: str) -> RealtimeSession:
        return RealtimeSession(
            topics=[{"name": topic, "auth": "none"} for topic in topics],
            rules=standard_rules(),
        )

    def latest(self, session: RealtimeSession) -> dict:
        return session.sent[-1]

    def test_generated_types_are_exported(self) -> None:
        for name in (
            "PegPricesData",
            "PegPricesEvent",
            "PegPricesParams",
            "ScannerTokensData",
            "ScannerTokensWindowEvent",
            "TokenCandleData",
            "TokenCandlesEvent",
            "TokenSwapsEvent",
            "TokenHoldersEvent",
            "WatchlistFeedEvent",
            "TopicEvent",
            "TopicParams",
        ):
            self.assertIn(name, realtime_module.__all__)
            self.assertTrue(hasattr(realtime_module, name), name)
        self.assertTrue(issubclass(Handle, object))
        self.assertIs(PegPricesData, realtime_module.PegPricesData)
        self.assertIs(PegPricesEvent, realtime_module.PegPricesEvent)

    def test_peg_prices_helper(self) -> None:
        session = self.make_session("peg-prices")
        handle = subscribe_peg_prices(session)
        self.assertIsInstance(handle, Handle)
        self.assertEqual(handle.topic, "peg-prices")
        self.assertEqual(self.latest(session)["topic"], "peg-prices")
        self.assertEqual(self.latest(session)["type"], "subscribe")

    def test_scanner_helper_uses_params_as_identity(self) -> None:
        session = self.make_session("scanner:tokens")
        handle = subscribe_scanner_tokens(
            session, {"view": "new", "endCursor": "c1", "limit": 10}
        )
        frame = self.latest(session)
        self.assertEqual(frame["topic"], "scanner:tokens")
        self.assertEqual(frame["params"]["endCursor"], "c1")
        self.assertEqual(
            handle.key_params,
            {"view": "new", "limit": 10},
        )
        self.assertIsNotNone(ScannerTokensData)
        self.assertIsNotNone(ScannerUpdateData)

    def test_token_candle_helpers_build_topic_and_separate_query(self) -> None:
        session = self.make_session(
            "token:SOL:pair:candle:1m",
            "token:SOL:pair:candle:1m:live",
        )
        first = subscribe_token_candle_default(
            session, {"chain": "SOL", "address": "pair", "timeframe": "1m"}
        )
        self.assertEqual(self.latest(session)["topic"], "token:SOL:pair:candle:1m")
        self.assertEqual(self.latest(session)["params"], {})
        self.assertEqual(
            first.key_params,
            {"chain": "SOL", "address": "pair", "timeframe": "1m"},
        )

        second = subscribe_token_candle(
            session,
            {
                "chain": "SOL",
                "address": "pair",
                "timeframe": "1m",
                "mode": "live",
            },
        )
        self.assertEqual(
            self.latest(session)["topic"], "token:SOL:pair:candle:1m:live"
        )
        self.assertEqual(second.topic, "token:SOL:pair:candle:1m:live")
        self.assertIsNotNone(TokenCandleData)

    def test_token_swaps_and_holders_helpers(self) -> None:
        session = self.make_session(
            "token:SOL:pair:swaps", "token:SOL:pair:holders"
        )
        swaps = subscribe_token_swaps(
            session,
            {"chain": "SOL", "address": "pair"},
            {"limit": 10, "side": "BUY"},
        )
        self.assertEqual(self.latest(session)["topic"], "token:SOL:pair:swaps")
        self.assertEqual(
            self.latest(session)["params"], {"limit": 10, "side": "BUY"}
        )
        self.assertEqual(
            swaps.key_params,
            {"chain": "SOL", "address": "pair", "limit": 10, "side": "BUY"},
        )

        holders = subscribe_token_holders(
            session,
            {"chain": "SOL", "address": "pair"},
            {"endCursor": "c2"},
        )
        self.assertEqual(self.latest(session)["topic"], "token:SOL:pair:holders")
        self.assertEqual(self.latest(session)["params"], {"endCursor": "c2"})
        self.assertIsNotNone(swaps)
        self.assertIsNotNone(holders)
        self.assertIsNotNone(TokenSwapsData)
        self.assertIsNotNone(TokenHoldersData)

    def test_watchlist_helpers_build_family_and_source_topics(self) -> None:
        session = self.make_session(
            "watchlist:all", "watchlist:wallets", "watchlist:wallets:u1"
        )
        all_handle = subscribe_watchlist_all(session)
        self.assertEqual(self.latest(session)["topic"], "watchlist:all")
        self.assertEqual(all_handle.key_params, {})

        family_handle = subscribe_watchlist_wallets(session)
        self.assertEqual(self.latest(session)["topic"], "watchlist:wallets")
        self.assertEqual(family_handle.key_params, {})

        user_handle = subscribe_watchlist_wallets_id(session, {"id": "u1"})
        self.assertEqual(self.latest(session)["topic"], "watchlist:wallets:u1")
        self.assertEqual(user_handle.key_params, {"id": "u1"})
        self.assertIsNotNone(WatchlistFeedData)

    def test_non_standard_generated_helper(self) -> None:
        session = self.make_session("page:terminal:SOL:pair")
        handle = subscribe_page_terminal(
            session,
            {"chain": "SOL", "address": "pair"},
            {"sources": {"calls": True, "swaps": True}},
        )
        self.assertEqual(self.latest(session)["topic"], "page:terminal:SOL:pair")
        self.assertEqual(
            self.latest(session)["params"],
            {"sources": {"calls": True, "swaps": True}},
        )
        self.assertIsNotNone(handle)


if __name__ == "__main__":
    unittest.main()

    def test_cursor_change_reuses_subscription_and_updates_params(self) -> None:
        session = self.make_session("scanner:tokens")
        first = subscribe_scanner_tokens(
            session, {"view": "new", "endCursor": "c1"}
        )
        ack = self.latest(session)
        session.receive(
            {
                "type": "subscribed",
                "topic": "scanner:tokens",
                "subId": "s1",
                "requestId": ack["requestId"],
            }
        )
        second = subscribe_scanner_tokens(
            session, {"view": "new", "endCursor": "c2"}
        )
        update = self.latest(session)
        self.assertEqual(second.entry.key, first.entry.key)
        self.assertEqual(update["type"], "update_params")
        self.assertEqual(update["params"], {"view": "new", "endCursor": "c2"})
