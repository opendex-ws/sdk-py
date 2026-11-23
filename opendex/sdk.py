from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Mapping

import httpx

from .realtime import RealtimeSession
from .realtime.rest_operations_generated import REST_OPERATIONS
from .rest.client import AsyncOpendexApi, OpendexApi
from .rest.core.api_error import ApiError
from .rest.types.wallet_withdraw_confirm_response import WalletWithdrawConfirmResponse
from .rest.types.wallet_withdraw_response import WalletWithdrawResponse
from .withdrawals import AsyncWalletWithdrawalClient, WalletWithdrawalClient


def _value(value: Any) -> Any:
    return value() if callable(value) else value


class RestSnapshotSource:
    """Execute a snapshot operation through the REST transport."""

    def __init__(
        self,
        *,
        base_url: str,
        token: str | Callable[[], str | None] | None = None,
        api_key: str | None = None,
        headers: Mapping[str, str] | None = None,
        client: httpx.Client | None = None,
        transport: Any | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._api_key = api_key
        self._headers = dict(headers or {})
        self._client = client or httpx.Client()
        self._transport = transport

    def __call__(
        self,
        operation_id: str | None,
        params: dict[str, Any],
        context: dict[str, Any],
    ) -> Any:
        if not operation_id:
            raise ValueError("snapshot operation id is required")
        operation = REST_OPERATIONS.get(operation_id)
        if operation is None:
            raise ValueError(f"unknown snapshot operation {operation_id}")

        merged: dict[str, Any] = {
            **(context.get("keyParams") or {}),
            **params,
        }
        if merged.get("cursor") is None and merged.get("endCursor") is not None:
            merged["cursor"] = merged["endCursor"]
        merged.pop("endCursor", None)

        path = str(operation["path"])
        for name in operation["pathParams"]:
            value = merged.get(name, (context.get("keyParams") or {}).get(name))
            if value is None:
                raise ValueError(f"snapshot {operation_id} is missing path param {name}")
            path = path.replace("{" + name + "}", str(value))
            merged.pop(name, None)

        query: dict[str, Any] = {}
        for name in operation["queryParams"]:
            value = merged.get(name)
            if value is not None:
                query[name] = value

        headers = dict(self._headers)
        token = _value(self._token)
        if token:
            headers["Authorization"] = f"Bearer {token}"
        api_key = self._api_key
        if api_key:
            headers["X-API-Key"] = api_key

        body = None
        if operation["body"]:
            body = {key: value for key, value in merged.items() if key not in query}
            headers["Content-Type"] = operation.get("contentType") or "application/json"

        if self._transport is not None:
            response = self._transport.request(
                path.lstrip("/"),
                method=str(operation["method"]),
                params=query or None,
                json=body,
                headers={"Content-Type": headers["Content-Type"]} if "Content-Type" in headers else None,
            )
        else:
            response = self._client.request(
                str(operation["method"]),
                self._base_url + path,
                params=query,
                json=body,
                headers=headers,
            )
        if response.is_error:
            try:
                detail: Any = response.json()
            except ValueError:
                detail = response.text
            raise ApiError(
                status_code=response.status_code,
                headers=dict(response.headers),
                body=detail,
            )
        return response.json()


@dataclass
class OpenDexSdk:
    rest: OpendexApi
    realtime: Any
    snapshots: RestSnapshotSource
    withdrawals: WalletWithdrawalClient

    def create_session(self, **options: Any) -> RealtimeSession:
        options.setdefault("snapshot_provider", self.snapshots)
        return RealtimeSession(**options)

    def prepare_wallet_withdrawal_exact(self, **options: Any) -> WalletWithdrawResponse:
        """Prepare a withdrawal with an exact decimal ``amount`` string."""

        return self.withdrawals.prepare(**options)

    def confirm_wallet_withdrawal(
        self, **options: Any
    ) -> WalletWithdrawConfirmResponse:
        """Confirm a prepared withdrawal through the generated REST client."""

        return self.rest.user_v2.confirm_wallet_withdrawal(**options)


def create_opendex_sdk(
    *,
    base_url: str,
    api_key: str = "",
    token: str | Callable[[], str | None] | None = None,
    headers: Mapping[str, str] | None = None,
    client: httpx.Client | None = None,
    rest_options: Mapping[str, Any] | None = None,
) -> OpenDexSdk:
    """Create one SDK with REST, realtime, and REST-backed snapshots."""

    from . import realtime

    http_client = client or httpx.Client()
    rest = OpendexApi(
        base_url=base_url,
        api_key=api_key,
        token=token,
        headers=dict(headers or {}),
        httpx_client=http_client,
        **(dict(rest_options or {})),
    )
    transport = rest._client_wrapper.httpx_client
    snapshots = RestSnapshotSource(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        client=http_client,
        transport=transport,
    )
    withdrawals = WalletWithdrawalClient(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        client=http_client,
        transport=transport,
    )
    return OpenDexSdk(
        rest=rest,
        realtime=realtime,
        snapshots=snapshots,
        withdrawals=withdrawals,
    )


@dataclass
class AsyncOpenDexSdk:
    """Async REST facade with the same realtime runtime and snapshot source."""

    rest: AsyncOpendexApi
    realtime: Any
    snapshots: RestSnapshotSource
    withdrawals: AsyncWalletWithdrawalClient

    def create_session(self, **options: Any) -> RealtimeSession:
        options.setdefault("snapshot_provider", self.snapshots)
        return RealtimeSession(**options)

    async def prepare_wallet_withdrawal_exact(self, **options: Any) -> WalletWithdrawResponse:
        return await self.withdrawals.prepare(**options)

    async def confirm_wallet_withdrawal(
        self, **options: Any
    ) -> WalletWithdrawConfirmResponse:
        return await self.rest.user_v2.confirm_wallet_withdrawal(**options)


def create_opendex_sdk_async(
    *,
    base_url: str,
    api_key: str = "",
    token: str | Callable[[], str | None] | None = None,
    headers: Mapping[str, str] | None = None,
    client: httpx.AsyncClient | None = None,
    snapshot_client: httpx.Client | None = None,
    rest_options: Mapping[str, Any] | None = None,
) -> AsyncOpenDexSdk:
    """Create the async REST facade with a sync snapshot bridge for the session."""

    from . import realtime

    async_client = client or httpx.AsyncClient()
    rest = AsyncOpendexApi(
        base_url=base_url,
        api_key=api_key,
        token=token,
        headers=dict(headers or {}),
        httpx_client=async_client,
        **(dict(rest_options or {})),
    )
    # The realtime session is synchronous. Use a small sync generated REST
    # wrapper for snapshots so they still get the same auth, timeout, retries,
    # and error handling as REST without re-entering the async transport.
    sync_http = snapshot_client or httpx.Client()
    snapshot_rest = OpendexApi(
        base_url=base_url,
        api_key=api_key,
        token=token,
        headers=dict(headers or {}),
        httpx_client=sync_http,
        **(dict(rest_options or {})),
    )
    snapshots = RestSnapshotSource(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        client=sync_http,
        transport=snapshot_rest._client_wrapper.httpx_client,
    )
    withdrawals = AsyncWalletWithdrawalClient(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        transport=rest._client_wrapper.httpx_client,
    )
    return AsyncOpenDexSdk(
        rest=rest,
        realtime=realtime,
        snapshots=snapshots,
        withdrawals=withdrawals,
    )
