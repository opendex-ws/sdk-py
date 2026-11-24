"""Shared error envelope for REST, realtime, and local validation failures.

Concrete SDK errors keep their existing classes and fields, but every one of
them exposes the same ``layer``, ``code``, ``retryable``, ``status_code``,
``details``, and ``cause`` attributes. That lets callers handle retries,
logging, and display without branching on unrelated error hierarchies.
"""

from __future__ import annotations

from typing import Any, Literal

ErrorLayer = Literal["rest", "realtime", "validation", "transport"]


class OpendexError(Exception):
    """Base class for every error raised by the SDK envelope."""

    def __init__(
        self,
        *,
        layer: ErrorLayer,
        code: str,
        message: str | None = None,
        retryable: bool = False,
        status_code: int | None = None,
        details: Any = None,
        cause: BaseException | None = None,
    ) -> None:
        self.layer = layer
        self.code = code
        self.message = message or code
        self.retryable = retryable
        self.status_code = status_code
        self.details = details
        self.cause = cause
        super().__init__(self.message)

    def __str__(self) -> str:
        return self.message


class OpendexValidationError(OpendexError, ValueError):
    """A request was rejected locally, before any network call."""

    def __init__(
        self,
        *,
        code: str,
        message: str | None = None,
        details: Any = None,
        cause: BaseException | None = None,
    ) -> None:
        super().__init__(
            layer="validation",
            code=code,
            message=message,
            details=details,
            cause=cause,
        )


class OpendexTransportError(OpendexError):
    """A transport or network failure below the HTTP status layer."""

    def __init__(
        self,
        *,
        code: str = "TRANSPORT_REQUEST_FAILED",
        message: str | None = None,
        retryable: bool = True,
        details: Any = None,
        cause: BaseException | None = None,
    ) -> None:
        super().__init__(
            layer="transport",
            code=code,
            message=message,
            retryable=retryable,
            details=details,
            cause=cause,
        )


def as_opendex_error(
    error: BaseException,
    *,
    layer: ErrorLayer = "transport",
    code: str = "UNKNOWN_ERROR",
) -> OpendexError:
    """Normalize an arbitrary exception into the shared envelope."""

    if isinstance(error, OpendexError):
        return error
    return OpendexError(
        layer=layer,
        code=code,
        message=str(error) or code,
        cause=error,
    )
