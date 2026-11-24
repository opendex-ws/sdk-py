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

from .errors import OpendexTransportError, OpendexValidationError
from .rest.core.api_error import ApiError
from .rest.errors.conflict_error import ConflictError
from .rest.errors.forbidden_error import ForbiddenError
from .rest.errors.not_implemented_error import NotImplementedError
from .rest.errors.service_unavailable_error import ServiceUnavailableError
from .rest.errors.unauthorized_error import UnauthorizedError
from .rest.errors.unprocessable_entity_error import UnprocessableEntityError
from .rest.types.wallet_withdraw_response import WalletWithdrawResponse

_AMOUNT_PATTERN = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")
_EXACT_AMOUNT_SENTINEL = "__OPENDEX_EXACT_AMOUNT__"
_WITHDRAW_PATH = "/v2/user/wallets/withdraw"


def _value(value: Any) -> Any:
    return value() if callable(value) else value


def _validate_amount(amount: str) -> None:
    if not _AMOUNT_PATTERN.fullmatch(amount) or not re.search(r"[1-9]", amount):
        raise OpendexValidationError(
            code="INVALID_AMOUNT",
            message=f"Invalid withdrawal amount: {amount!r}",
        )


def _withdrawal_body(
    *,
    amount: str,
    chain: str,
    destination_address: str,
    withdraw_native: bool | None,
    token_address: str | None,
    funding_operation_id: str | None,
) -> str:
    _validate_amount(amount)
    payload: dict[str, Any] = {
        "amount": _EXACT_AMOUNT_SENTINEL,
        "chain": chain,
        "destinationAddress": destination_address,
    }
    if token_address is not None:
        if withdraw_native is not None:
            raise OpendexValidationError(
                code="INVALID_WITHDRAWAL",
                message="send either token_address or withdraw_native, not both",
            )
        payload["tokenAddress"] = token_address
    else:
        if withdraw_native is not True:
            raise OpendexValidationError(
                code="INVALID_WITHDRAWAL",
                message="withdraw_native must be true for a native withdrawal",
            )
        payload["withdrawNative"] = True
    if funding_operation_id is not None:
        payload["fundingOperationId"] = funding_operation_id
    return json.dumps(payload).replace(json.dumps(_EXACT_AMOUNT_SENTINEL), amount)


def _raise_for_withdrawal(response: httpx.Response) -> None:
    if not response.is_error:
        return
    try:
        error_body: Any = response.json()
    except ValueError:
        error_body = response.text
    error_headers = dict(response.headers)
    error_classes = {
        401: UnauthorizedError,
        403: ForbiddenError,
        409: ConflictError,
        422: UnprocessableEntityError,
        501: NotImplementedError,
        503: ServiceUnavailableError,
    }
    error_class = error_classes.get(response.status_code)
    if error_class is not None:
        raise error_class(body=error_body, headers=error_headers)
    raise ApiError(
        status_code=response.status_code,
        headers=error_headers,
        body=error_body,
    )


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
        transport: Any | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._api_key = api_key
        self._headers = dict(headers or {})
        self._client = client
        # A generated rest HttpClient already owns base URL, auth, API key,
        # retries, timeout, and logging. Prefer it over a duplicate raw client.
        self._transport = transport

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

        body = _withdrawal_body(
            amount=amount,
            chain=chain,
            destination_address=destination_address,
            withdraw_native=withdraw_native,
            token_address=token_address,
            funding_operation_id=funding_operation_id,
        )

        if self._transport is not None:
            response = self._transport.request(
                _WITHDRAW_PATH.lstrip("/"),
                method="POST",
                content=body.encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
        else:
            headers = dict(self._headers)
            headers["Content-Type"] = "application/json"
            token = _value(self._token)
            if token:
                headers["Authorization"] = f"Bearer {token}"
            if self._api_key:
                headers["X-API-Key"] = self._api_key
            if self._client is None:
                self._client = httpx.Client()
            try:
                response = self._client.post(
                    self._base_url + _WITHDRAW_PATH,
                    content=body,
                    headers=headers,
                )
            except httpx.HTTPError as error:
                raise OpendexTransportError(
                    code="TRANSPORT_REQUEST_FAILED",
                    message=str(error) or "withdrawal request failed",
                    cause=error,
                ) from error
        _raise_for_withdrawal(response)
        return WalletWithdrawResponse.model_validate(response.json())


class AsyncWalletWithdrawalClient:
    """Async exact-decimal withdrawal client for the async combined facade."""

    def __init__(
        self,
        *,
        base_url: str,
        token: str | Callable[[], str | None] | None = None,
        api_key: str = "",
        headers: Mapping[str, str] | None = None,
        client: httpx.AsyncClient | None = None,
        transport: Any | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._api_key = api_key
        self._headers = dict(headers or {})
        self._client = client
        self._transport = transport

    async def prepare(
        self,
        *,
        amount: str,
        chain: str,
        destination_address: str,
        withdraw_native: bool | None = None,
        token_address: str | None = None,
        funding_operation_id: str | None = None,
    ) -> WalletWithdrawResponse:
        body = _withdrawal_body(
            amount=amount,
            chain=chain,
            destination_address=destination_address,
            withdraw_native=withdraw_native,
            token_address=token_address,
            funding_operation_id=funding_operation_id,
        )
        if self._transport is not None:
            response = await self._transport.request(
                _WITHDRAW_PATH.lstrip("/"),
                method="POST",
                content=body.encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
        else:
            headers = dict(self._headers)
            headers["Content-Type"] = "application/json"
            token = _value(self._token)
            if token:
                headers["Authorization"] = f"Bearer {token}"
            if self._api_key:
                headers["X-API-Key"] = self._api_key
            if self._client is None:
                self._client = httpx.AsyncClient()
            try:
                response = await self._client.post(
                    self._base_url + _WITHDRAW_PATH,
                    content=body,
                    headers=headers,
                )
            except httpx.HTTPError as error:
                raise OpendexTransportError(
                    code="TRANSPORT_REQUEST_FAILED",
                    message=str(error) or "withdrawal request failed",
                    cause=error,
                ) from error
        _raise_for_withdrawal(response)
        return WalletWithdrawResponse.model_validate(response.json())
