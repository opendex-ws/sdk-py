"""OpenDEX SDK: generated REST client plus the realtime runtime.

The REST half pulls in httpx/pydantic. It is loaded lazily so the realtime
runtime remains usable with the standard library alone.
"""

from __future__ import annotations

import importlib
from typing import Any

from . import realtime
from .errors import (
    OpendexError,
    OpendexTransportError,
    OpendexValidationError,
    as_opendex_error,
)

__all__ = [
    "OpendexApi",
    "OpendexError",
    "OpendexTransportError",
    "OpendexValidationError",
    "as_opendex_error",
    "AsyncOpenDexSdk",
    "OpenDexSdk",
    "RestSnapshotSource",
    "WalletWithdrawalClient",
    "create_opendex_sdk",
    "create_opendex_sdk_async",
    "realtime",
    "rest",
]


def __getattr__(name: str) -> Any:
    if name == "rest":
        module = importlib.import_module(f"{__name__}.rest")
        globals()["rest"] = module
        return module
    if name == "OpendexApi":
        module = importlib.import_module(f"{__name__}.rest.client")
        value = module.OpendexApi
        globals()[name] = value
        return value
    if name in {
        "AsyncOpenDexSdk",
        "OpenDexSdk",
        "RestSnapshotSource",
        "create_opendex_sdk",
        "create_opendex_sdk_async",
    }:
        module = importlib.import_module(f"{__name__}.sdk")
        value = getattr(module, name)
        globals()[name] = value
        return value
    if name == "WalletWithdrawalClient":
        module = importlib.import_module(f"{__name__}.withdrawals")
        value = module.WalletWithdrawalClient
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
