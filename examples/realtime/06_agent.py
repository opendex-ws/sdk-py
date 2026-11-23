"""End-to-end agent example.

This is the flow a market-making bot, portfolio agent, or signed-in user would
run:

1. create one combined REST + realtime SDK
2. read the profile, wallets, and affiliate balances
3. paginate the scanner and choose a token to watch
4. subscribe to scanner and token-swap topics over WebSocket
5. bootstrap swaps from REST, then merge live events
6. prepare an exact-decimal withdrawal without broadcasting it

Required environment:

    OPENDEX_BASE_URL   REST base URL
    OPENDEX_TOKEN      JWT used by REST and the WebSocket
    OPENDEX_WS_URL     WebSocket URL

Optional:

    OPENDEX_API_KEY, OPENDEX_RUN_SECONDS (default 15)
    OPENDEX_WITHDRAW_ADDRESS, OPENDEX_WITHDRAW_AMOUNT, OPENDEX_WITHDRAW_CHAIN
    OPENDEX_CONFIRM_WITHDRAWAL=1, OPENDEX_WITHDRAW_SIGNATURE

Run:

    pip install -e 'sdks/python[websockets]'
    PYTHONPATH=sdks/python python3 sdks/python/examples/realtime/06_agent.py

The realtime runtime is synchronous. A production bot usually runs the socket
receive loop in a thread and feeds frames into ``session.receive``; this example
does exactly that so timers and shutdown stay responsive.
"""

from __future__ import annotations

import os
import queue
import threading
import time
from typing import Any, Callable

from opendex import create_opendex_sdk
from opendex.rest import WalletWithdrawOwnerProof


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Set {name} before running the agent example.")
    return value


class TokenStore:
    def __init__(self, token: str) -> None:
        self._token = token

    def get_token(self, context: dict[str, Any]) -> str | None:
        print("token requested for", context.get("reason"))
        return self._token


class FramePump:
    """Drive the synchronous session from a socket receive thread."""

    def __init__(self, transport: Any) -> None:
        self._transport = transport
        self._frames: queue.Queue[Any] = queue.Queue()
        self._last_tick = time.monotonic()
        self._thread = threading.Thread(target=self._read, daemon=True)

    def start(self) -> None:
        self._thread.start()

    def _read(self) -> None:
        while True:
            try:
                self._frames.put(self._transport.recv())
            except Exception:
                self._frames.put(None)
                return

    def _tick(self, session: Any) -> None:
        now = time.monotonic()
        elapsed_ms = int((now - self._last_tick) * 1000)
        self._last_tick = now
        if elapsed_ms > 0:
            session.advance_time(elapsed_ms)

    def pump_until(
        self,
        session: Any,
        predicate: Callable[[], bool],
        label: str,
        timeout: float = 20.0,
    ) -> None:
        deadline = time.monotonic() + timeout
        while not predicate():
            self._tick(session)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"{label} did not become ready")
            frame = self._frames.get(timeout=remaining)
            if frame is None:
                raise RuntimeError(f"socket closed while waiting for {label}")
            session.receive(frame)

    def pump_for(self, session: Any, seconds: float) -> None:
        deadline = time.monotonic() + seconds
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return
            self._tick(session)
            try:
                frame = self._frames.get(timeout=min(remaining, 1.0))
            except queue.Empty:
                continue
            if frame is None:
                return
            session.receive(frame)


def read_portfolio(sdk: Any) -> None:
    profile = sdk.rest.user_v2.user_get_profile()
    print(
        f"profile {profile.username} ({profile.id}) level={profile.level} "
        f"trades={profile.total_trades} pnl={profile.total_pnl_usd_str}"
    )

    wallets = sdk.rest.user_v2.user_get_wallets()
    print(f"portfolio total=${wallets.total_assets_usd}")
    for chain, wallet in wallets.app_wallets.items():
        print(
            f"  {chain} managed={wallet.address} assets={len(wallet.assets)} "
            f"value=${wallet.total_value_usd}"
        )

    affiliate = sdk.rest.referral_v2.referral_withdrawal_summary()
    print(
        f"affiliate {affiliate.status} recipient={affiliate.recipient} "
        f"SOL={affiliate.sol.available_display} "
        f"USDC={affiliate.usdc.available_display}"
    )


def read_scanner(sdk: Any) -> dict[str, str]:
    # SyncPager fetches the next cursor page on demand.
    pager = sdk.rest.scanner_v2.scanner_tokens(view="new", time_frame="1H")
    candidates = []
    for token in pager:
        candidates.append(token)
        if len(candidates) >= 20:
            break

    target = next((token for token in candidates if token.chain == "SOL"), candidates[0])
    print(
        f"scanner {len(candidates)} candidates; watching "
        f"{target.token_symbol} {target.token_address} at ${target.quote.price_usd_str}"
    )
    return {"chain": target.chain, "address": target.token_address}


def run_realtime(sdk: Any, token: str, ws_url: str, target: dict[str, str]) -> None:
    from opendex.realtime import WebsocketsTransport

    transport = WebsocketsTransport(ws_url)
    session = sdk.create_session(
        transport=transport,
        token_provider=TokenStore(token),
        rules=sdk.realtime.standard_rules(),
        config={
            "maxQueuedEvents": 5_000,
            "maxFrameBytes": 8 * 1024 * 1024,
            "maxJsonDepth": 64,
        },
    )
    session.on_protocol_event(
        lambda event: print("realtime protocol", event.get("type"), event.get("reason", ""))
    )
    session.connect()

    pump = FramePump(transport)
    pump.start()

    try:
        scanner = sdk.realtime.subscribe_scanner_tokens(
            session, {"view": "new", "timeFrame": "1H"}
        )
        swaps = sdk.realtime.bootstrap_token_swaps(
            session,
            {"chain": target["chain"], "address": target["address"]},
            {"side": "BUY", "minUsd": "100"},
        )
        pump.pump_until(session, lambda: scanner.status == "ready", "scanner")
        pump.pump_until(session, lambda: swaps.status == "ready", "swaps")

        snapshot = swaps.snapshot()
        print(
            f"subscribed scanner={scanner.status} swaps={swaps.status} "
            f"snapshot={len(snapshot) if isinstance(snapshot, list) else '?'}"
        )

        scanner.on_event(
            lambda event: print(
                "scanner",
                event.get("event"),
                "rows=",
                len((event.get("data") or {}).get("tokens", [])),
            )
        )
        swaps.on_event(
            lambda event: print(
                "swaps",
                event.get("event"),
                "rows=",
                len(event.get("data") or []),
                "topic=",
                event.get("topic"),
            )
        )

        pump.pump_for(session, float(os.environ.get("OPENDEX_RUN_SECONDS", "15")))
        diagnostics = session.diagnostics()
        print(
            f"realtime diagnostics reconnects={diagnostics.get('reconnects')} "
            f"dropped={diagnostics.get('droppedEvents')} "
            f"auth={diagnostics.get('authState')}"
        )
    finally:
        session.close()
        transport.close()


def prepare_withdrawal(sdk: Any) -> None:
    destination = os.environ.get("OPENDEX_WITHDRAW_ADDRESS")
    if not destination:
        print("withdrawal skipped (set OPENDEX_WITHDRAW_ADDRESS to prepare one)")
        return

    prepared = sdk.prepare_wallet_withdrawal_exact(
        amount=os.environ.get("OPENDEX_WITHDRAW_AMOUNT", "0.01"),
        chain=os.environ.get("OPENDEX_WITHDRAW_CHAIN", "SOL"),
        destination_address=destination,
        withdraw_native=True,
    )
    print(
        f"prepared withdrawal model={prepared.signature_model} "
        f"source={prepared.source_address} "
        f"payloadBytes={len(prepared.transaction_to_sign)}"
    )
    if prepared.owner_proof is not None:
        print(
            f"owner proof ({prepared.owner_proof.kind}): "
            f"{prepared.owner_proof.message}"
        )

    signature = os.environ.get("OPENDEX_WITHDRAW_SIGNATURE")
    if os.environ.get("OPENDEX_CONFIRM_WITHDRAWAL") != "1" or not signature:
        print(
            "withdrawal not broadcast; set OPENDEX_CONFIRM_WITHDRAWAL=1 "
            "and OPENDEX_WITHDRAW_SIGNATURE to confirm"
        )
        return

    owner_proof = (
        WalletWithdrawOwnerProof(
            kind="wallet",
            signature=signature,
            ts=prepared.owner_proof.ts,
        )
        if prepared.owner_proof is not None
        and prepared.owner_proof.kind == "wallet"
        else None
    )
    confirmation = {"transaction_to_sign": prepared.transaction_to_sign}
    if owner_proof is None:
        confirmation["signature"] = signature
    else:
        confirmation["preview_id"] = prepared.owner_proof.preview_id
        confirmation["owner_proof"] = owner_proof
    confirmed = sdk.confirm_wallet_withdrawal(**confirmation)
    print(f"withdrawal {confirmed.status} signature={confirmed.signature}")


def main() -> None:
    base_url = require_env("OPENDEX_BASE_URL")
    token = require_env("OPENDEX_TOKEN")
    ws_url = require_env("OPENDEX_WS_URL")

    sdk = create_opendex_sdk(
        base_url=base_url,
        api_key=os.environ.get("OPENDEX_API_KEY", ""),
        token=token,
        headers={"X-OpenDEX-Client": "agent-example"},
    )

    read_portfolio(sdk)
    target = read_scanner(sdk)
    run_realtime(sdk, token, ws_url, target)
    prepare_withdrawal(sdk)


if __name__ == "__main__":
    main()
