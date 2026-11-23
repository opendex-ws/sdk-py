from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Mapping

import httpx

from .realtime import RealtimeSession
from .realtime.rest_operations_generated import REST_OPERATIONS
from .rest.client import OpendexApi
from .rest.types.wallet_withdraw_confirm_response import WalletWithdrawConfirmResponse
from .rest.types.wallet_withdraw_response import WalletWithdrawResponse
from .withdrawals import WalletWithdrawalClient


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
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._api_key = api_key
        self._headers = dict(headers or {})
        self._client = client or httpx.Client()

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

        response = self._client.request(
            str(operation["method"]),
            self._base_url + path,
            params=query,
            json=body,
            headers=headers,
        )
        if response.is_error:
            raise RuntimeError(
                f"snapshot {operation_id} failed with {response.status_code}: {response.text}"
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
    snapshots = RestSnapshotSource(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        client=http_client,
    )
    withdrawals = WalletWithdrawalClient(
        base_url=base_url,
        token=token,
        api_key=api_key,
        headers=headers,
        client=http_client,
    )
    return OpenDexSdk(
        rest=rest,
        realtime=realtime,
        snapshots=snapshots,
        withdrawals=withdrawals,
    )
