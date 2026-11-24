"""Realtime error envelope.

The runtime reports protocol and subscription failures as dictionaries so they
can be serialized into diagnostics. ``RealtimeError`` is the typed view of the
same payload and shares the SDK-wide error fields with REST and validation
errors.
"""

from __future__ import annotations

from typing import Any

from ..errors import OpendexError


class RealtimeError(OpendexError):
    def __init__(
        self,
        *,
        code: str,
        message: str | None = None,
        category: str | None = None,
        retryable: bool = False,
        request_id: str | None = None,
        sub_id: str | None = None,
        topic: str | None = None,
        params: Any = None,
        reason: str | None = None,
    ) -> None:
        self.category = category
        self.request_id = request_id
        self.sub_id = sub_id
        self.topic = topic
        self.params = params
        self.reason = reason
        super().__init__(
            layer="realtime",
            code=code,
            message=message,
            retryable=retryable,
            details={
                "category": category,
                "request_id": request_id,
                "sub_id": sub_id,
                "topic": topic,
                "params": params,
                "reason": reason,
            },
        )

    @classmethod
    def from_payload(
        cls,
        payload: dict[str, Any] | None,
        *,
        topic: str | None = None,
        sub_id: str | None = None,
        retryable: bool = False,
    ) -> "RealtimeError | None":
        if not payload:
            return None
        return cls(
            code=str(payload.get("code") or "SUBSCRIPTION_ERROR"),
            message=payload.get("message"),
            category=payload.get("category"),
            retryable=retryable,
            request_id=payload.get("requestId") or payload.get("request_id"),
            sub_id=sub_id or payload.get("subId") or payload.get("sub_id"),
            topic=topic or payload.get("topic"),
            params=payload.get("params"),
            reason=payload.get("reason"),
        )
