"""Exact-decimal wallet withdrawal preparation.

The generated request models type ``amount`` as ``float``. That cannot represent
every 9-decimal SOL or 18-decimal RH amount, and the API parses the raw JSON
number with a decimal parser. This client writes the amount as an unquoted JSON
number token, matching the wallet UI.
"""

from __future__ import annotations

import json
import re
from typing import Any, Callable, Mapping

import httpx

from .rest.core.api_error import ApiError
from .rest.types.wallet_withdraw_response import WalletWithdrawResponse

_AMOUNT_PATTERN = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")
_EXACT_AMOUNT_SENTINEL = "__OPENDEX_EXACT_AMOUNT__"
_WITHDRAW_PATH = "/v2/user/wallets/withdraw"


def _value(value: Any) -> Any:
    return value() if callable(value) else value


def _validate_amount(amount: str) -> None:
    if not _AMOUNT_PATTERN.fullmatch(amount) or not re.search(r"[1-9]", amount):
        raise ValueError(f"Invalid withdrawal amount: {amount!r}")


class WalletWithdrawalClient:
    """Prepare native or token withdrawals without losing decimal precision."""

    def __init__(
        self,
        *,
        base_url: str,
        token: str | Callable[[], str | None] | None = None,
        api_key: str = "",
        headers: Mapping[str, str] | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._api_key = api_key
        self._headers = dict(headers or {})
        self._client = client or httpx.Client()

    def prepare(
        self,
        *,
        amount: str,
        chain: str,
        destination_address: str,
        withdraw_native: bool | None = None,
        token_address: str | None = None,
        funding_operation_id: str | None = None,
    ) -> WalletWithdrawResponse:
        """Prepare a withdrawal using an exact decimal amount string."""

        _validate_amount(amount)

        payload: dict[str, Any] = {
            "amount": _EXACT_AMOUNT_SENTINEL,
            "chain": chain,
            "destinationAddress": destination_address,
        }
        if token_address is not None:
            if withdraw_native is not None:
                raise ValueError("send either token_address or withdraw_native, not both")
            payload["tokenAddress"] = token_address
        else:
            if withdraw_native is not True:
                raise ValueError("withdraw_native must be true for a native withdrawal")
            payload["withdrawNative"] = True
        if funding_operation_id is not None:
            payload["fundingOperationId"] = funding_operation_id

        body = json.dumps(payload).replace(
            json.dumps(_EXACT_AMOUNT_SENTINEL), amount
        )

        headers = dict(self._headers)
        headers["Content-Type"] = "application/json"
        token = _value(self._token)
        if token:
            headers["Authorization"] = f"Bearer {token}"
        if self._api_key:
            headers["X-API-Key"] = self._api_key

        response = self._client.post(
            self._base_url + _WITHDRAW_PATH,
            content=body,
            headers=headers,
        )
        if response.is_error:
            try:
                error_body: Any = response.json()
            except ValueError:
                error_body = response.text
            raise ApiError(
                status_code=response.status_code,
                headers=dict(response.headers),
                body=error_body,
            )
        return WalletWithdrawResponse.model_validate(response.json())
