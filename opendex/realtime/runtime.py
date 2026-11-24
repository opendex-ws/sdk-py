"""Native Python realtime runtime for the OpenDEX WebSocket contract.

The runtime is synchronous at its core. An asyncio transport adapter can feed frames
from an event loop, and subscriptions expose async iteration helpers. The conformance
tests drive the core with a fake transport and a manual clock.

See:
    docs/realtime-contract.md
    docs/live-rule-ir.md
"""

from __future__ import annotations

import heapq
import json
import sys
from dataclasses import dataclass, field
from typing import (
    Any,
    AsyncIterator,
    Callable,
    Generic,
    Protocol,
    TypeVar,
    TypedDict,
    runtime_checkable,
)

DEFAULTS = {
    "commandTimeoutMs": 10_000,
    "reconnectDelayMs": 500,
    "maxQueuedEvents": 1000,
    "snapshotTimeoutMs": 10_000,
    "livenessTimeoutMs": 30_000,
    "batchWindowMs": 0,
    "maxReconnectAttempts": 5,
    "maxFrameBytes": 8 * 1024 * 1024,
    "maxJsonDepth": 64,
}

CURSOR_REASONS = {
    "CURSOR_EXPIRED",
    "CURSOR_KEY_MISMATCH",
    "CURSOR_INVALID",
    "PARAMS_INVALID",
    "SEED_TIMEOUT",
}

PROTOCOL_VERSION = "0.1.0"

TMessage = TypeVar("TMessage")

def exceeds_depth(value: Any, limit: int) -> bool:
    """Return True when a parsed JSON value nests deeper than ``limit``.

    Iterative on purpose: a malicious frame must not be able to exhaust the Python
    call stack before it is rejected.
    """
    stack: list[tuple[Any, int]] = [(value, 0)]
    seen: set[int] = set()
    while stack:
        item, depth = stack.pop()
        if depth > limit:
            return True
        if isinstance(item, (dict, list, tuple)):
            if id(item) in seen:
                continue
            seen.add(id(item))
        if isinstance(item, dict):
            for child in item.values():
                stack.append((child, depth + 1))
        elif isinstance(item, (list, tuple)):
            for child in item:
                stack.append((child, depth + 1))
    return False


def _json_string_bytes(value: str) -> int:
    return len(json.dumps(value, ensure_ascii=False).encode("utf-8"))


def _frame_size(value: Any) -> int:
    """Estimate the UTF-8 JSON byte size without serializing the whole frame."""

    if isinstance(value, str):
        return len(value.encode("utf-8"))
    if isinstance(value, (bytes, bytearray)):
        return len(value)
    if value is None:
        return 4
    if isinstance(value, bool):
        return 5 if value else 4
    if isinstance(value, (int, float)):
        return len(str(value))
    if isinstance(value, (list, tuple)):
        if not value:
            return 2
        return 2 + sum(_frame_size(item) for item in value) + len(value) - 1
    if isinstance(value, dict):
        if not value:
            return 2
        total = 2
        first = True
        for key, item in value.items():
            if not first:
                total += 1
            first = False
            total += _json_string_bytes(str(key)) + 1 + _frame_size(item)
        return total
    try:
        return len(canonical_json(value).encode("utf-8"))
    except (TypeError, ValueError, RecursionError):
        return 0


@runtime_checkable
class TokenProvider(Protocol):
    """Supplies a token for ``connect`` and ``reconnect`` authentication."""

    def get_token(self, context: dict[str, Any]) -> str | None: ...


if sys.version_info >= (3, 11):

    class RealtimeEvent(TypedDict, Generic[TMessage]):
        topic: str
        event: str
        eventType: str
        data: TMessage
        meta: dict[str, Any]

    class RealtimeBatch(TypedDict, Generic[TMessage]):
        events: list[RealtimeEvent[TMessage]]
        state: Any

else:  # pragma: no cover - Python 3.10 has no generic TypedDicts

    class RealtimeEvent(TypedDict, total=False):
        topic: str
        event: str
        eventType: str
        data: Any
        meta: dict[str, Any]

    class RealtimeBatch(TypedDict, total=False):
        events: list[RealtimeEvent]
        state: Any


def fingerprint(value: Any) -> str:
    data = canonical_json(value)
    digest = 0xCBF29CE484222325
    for character in data:
        digest ^= ord(character)
        digest = (digest * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return f"{digest:016x}"


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def clone(value: Any) -> Any:
    """Copy JSON-shaped state structurally; hot reducers avoid a JSON round-trip."""

    if isinstance(value, dict):
        return {key: clone(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clone(item) for item in value]
    return value


def deep_equal(left: Any, right: Any) -> bool:
    return canonical_json(left) == canonical_json(right)


def is_plain_object(value: Any) -> bool:
    return isinstance(value, dict)


def get_path(root: Any, path: str | None) -> Any:
    if not path:
        return None
    normalized = path
    if not normalized.startswith("$") and not normalized.startswith(".") and not normalized.startswith("["):
        normalized = "." + normalized
    current = root
    index = 1 if normalized.startswith("$") else 0
    while index < len(normalized):
        char = normalized[index]
        if char == ".":
            index += 1
            start = index
            while index < len(normalized) and normalized[index] not in ".[":
                index += 1
            key = normalized[start:index]
            if not isinstance(current, (dict, list)):
                return None
            if isinstance(current, list):
                try:
                    current = current[int(key)]
                except (ValueError, IndexError):
                    return None
            else:
                current = current.get(key)
        elif char == "[":
            end = normalized.find("]", index)
            if end < 0:
                return None
            key = normalized[index + 1 : end]
            if not isinstance(current, list):
                return None
            try:
                current = current[int(key)]
            except (ValueError, IndexError):
                return None
            index = end + 1
        else:
            return None
    return current


def scalar_key(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return canonical_json(value)


def render_key(template: str | None, row: Any) -> str | None:
    if not template:
        return None
    if "{" not in template:
        return scalar_key(get_path(row, template))
    out: list[str] = []
    index = 0
    while index < len(template):
        char = template[index]
        if char == "{" and index + 1 < len(template) and template[index + 1] == "{":
            out.append("{")
            index += 2
            continue
        if char == "}" and index + 1 < len(template) and template[index + 1] == "}":
            out.append("}")
            index += 2
            continue
        if char == "{":
            end = template.find("}", index + 1)
            if end < 0:
                raise ValueError(f"unclosed key template: {template}")
            part = scalar_key(get_path(row, template[index + 1 : end]))
            if part is None:
                return None
            out.append(part)
            index = end + 1
            continue
        out.append(char)
        index += 1
    return "".join(out)


def row_key(row: Any, rule: dict | None, override: str | None = None) -> str | None:
    state = (rule or {}).get("state") or {}
    template = override or state.get("key") or "id"
    return render_key(template, row)


def window_id_of(frame: dict) -> str | None:
    meta = frame.get("meta") or {}
    direct = meta.get("windowId")
    if isinstance(direct, str):
        return direct
    nested = meta.get("window") or {}
    value = nested.get("windowId")
    return value if isinstance(value, str) else None


def end_cursor_of(frame: dict) -> str | None:
    meta = frame.get("meta") or {}
    direct = meta.get("endCursor")
    if isinstance(direct, str):
        return direct
    nested = meta.get("window") or {}
    value = nested.get("endCursor")
    return value if isinstance(value, str) else None


def normalize_windows(windows: Any) -> dict:
    if not isinstance(windows, dict):
        return {}
    return {key: dict(value) for key, value in windows.items() if isinstance(value, dict)}


def collect_topics(value: Any, out: set[str] | None = None, seen: set[int] | None = None) -> set[str]:
    if out is None:
        out = set()
    if seen is None:
        seen = set()
    if value is None or not isinstance(value, (dict, list)):
        return out
    if id(value) in seen:
        return out
    seen.add(id(value))
    if isinstance(value, list):
        for item in value:
            collect_topics(item, out, seen)
        return out
    topic = value.get("topic")
    if isinstance(topic, str):
        out.add(topic)
    for child in value.values():
        collect_topics(child, out, seen)
    return out


def snapshot_key(rule: dict | None, frame: dict) -> str:
    if not rule:
        return "default"
    delivery = rule.get("delivery") or {}
    configured = ((delivery.get("events") or {}).get(frame.get("event") or "") or {}).get("key")
    if not configured:
        return "default"
    if configured == "window":
        meta = frame.get("meta") or {}
        window_id = meta.get("windowId")
        return window_id if isinstance(window_id, str) else "default"
    if configured == "state":
        return "state"
    return configured


def empty_state(kind: str | None) -> Any:
    if kind in ("collection", "log", "timeseries", "pages"):
        return []
    if kind == "page":
        return {"rows": [], "cursor": None, "nextCursor": None, "prevCursor": None}
    if kind == "counter":
        return {}
    return None


def map_reason(reason: Any) -> str:
    if reason in {
        "CURSOR_EXPIRED",
        "CURSOR_KEY_MISMATCH",
        "CURSOR_INVALID",
        "PARAMS_INVALID",
        "TOPIC_INVALID",
        "SEED_TIMEOUT",
    }:
        return reason
    if reason == "UNAUTHORIZED":
        return "AUTH_FAILED"
    if reason == "backpressure":
        return "BACKPRESSURE"
    return "COMMAND_REJECTED" if reason else "PROTOCOL_UNKNOWN_CONTROL"


def topic_matches(template: str, topic: str) -> bool:
    if template == topic:
        return True
    template_parts = template.split(":")
    topic_parts = topic.split(":")
    if len(template_parts) != len(topic_parts):
        return False
    for expected, actual in zip(template_parts, topic_parts):
        if expected == "*":
            continue
        if expected.startswith("{") and expected.endswith("}"):
            continue
        if expected != actual:
            return False
    return True


@dataclass(eq=False)
class Handle(Generic[TMessage]):
    id: str
    topic: str
    key_params: Any
    params: Any
    entry: Any = None
    request_id: str | None = None
    status: str = "pending"
    error: dict | None = None
    events: list[RealtimeEvent[TMessage]] = field(default_factory=list)
    close_reason: str | None = None
    session: Any = None
    event_handlers: list[Callable[[RealtimeEvent[TMessage]], None]] = field(default_factory=list)
    batch_handlers: list[Callable[[RealtimeBatch[TMessage]], None]] = field(default_factory=list)
    resync_handlers: list[Callable[[dict[str, Any]], None]] = field(default_factory=list)
    close_handlers: list[Callable[[str], None]] = field(default_factory=list)

    def on_event(
        self, handler: Callable[[RealtimeEvent[TMessage]], None]
    ) -> Callable[[], None]:
        self.event_handlers.append(handler)
        return lambda: self.event_handlers.remove(handler) if handler in self.event_handlers else None

    def on_batch(
        self, handler: Callable[[RealtimeBatch[TMessage]], None]
    ) -> Callable[[], None]:
        self.batch_handlers.append(handler)
        return lambda: self.batch_handlers.remove(handler) if handler in self.batch_handlers else None

    def on_resync(self, handler: Callable[[dict[str, Any]], None]) -> Callable[[], None]:
        self.resync_handlers.append(handler)
        return lambda: self.resync_handlers.remove(handler) if handler in self.resync_handlers else None

    def on_close(self, handler: Callable[[str], None]) -> Callable[[], None]:
        self.close_handlers.append(handler)
        return lambda: self.close_handlers.remove(handler) if handler in self.close_handlers else None

    def snapshot(self) -> Any:
        return clone(self.entry.state) if self.entry is not None else None

    def canonical_snapshot(self) -> Any:
        if self.entry is None or self.session is None:
            return None
        return self.session.canonical_state(self.entry)

    def source_state(self, source: str) -> Any:
        if self.entry is None:
            return None
        return clone(self.entry.source_states.get(source))

    def update_params(self, params: dict) -> None:
        if self.session is None:
            raise RuntimeError("handle has no session")
        self.session.update_params(self.id, params)

    def update_source(self, source: str, params: dict) -> None:
        if self.session is None:
            raise RuntimeError("handle has no session")
        self.session.update_source(self.id, source, params)

    def unsubscribe(self) -> None:
        if self.session is None:
            raise RuntimeError("handle has no session")
        self.session.unsubscribe(self.id)

    async def aiter_events(self) -> AsyncIterator[RealtimeEvent[TMessage]]:
        import asyncio

        queue: asyncio.Queue[RealtimeEvent[TMessage]] = asyncio.Queue()
        off = self.on_event(lambda event: queue.put_nowait(event))
        try:
            while True:
                yield await queue.get()
        finally:
            off()

    async def aiter_batches(self) -> AsyncIterator[RealtimeBatch[TMessage]]:
        import asyncio

        queue: asyncio.Queue[RealtimeBatch[TMessage]] = asyncio.Queue()
        off = self.on_batch(lambda batch: queue.put_nowait(batch))
        try:
            while True:
                yield await queue.get()
        finally:
            off()


@dataclass
class Entry:
    key: str
    topic: str
    key_params: Any
    params: Any
    descriptor: dict
    rule: Any = None
    request_id: str | None = None
    pending_request_id: str | None = None
    sub_id: str | None = None
    windows: dict = field(default_factory=dict)
    routing_topics: set[str] = field(default_factory=set)
    source_states: dict = field(default_factory=dict)
    ready: bool = False
    handles: list[Handle[Any]] = field(default_factory=list)
    state: Any = None
    queue: list = field(default_factory=list)
    flush_timer: Any = None
    updating: dict | None = None
    resyncing: bool = False
    replay: list = field(default_factory=list)
    resync: dict | None = None
    last_resync: dict | None = None
    error: dict | None = None
    bootstrap: dict | None = None
    bootstrapped: bool = False
    bootstrapping: bool = False
    bootstrap_epoch: int = 0


class RealtimeSession:
    def __init__(
        self,
        fixture: dict | None = None,
        verbose: bool = False,
        *,
        rule: dict | None = None,
        rules: list[dict] | None = None,
        config: dict | None = None,
        topics: list[dict] | None = None,
        transport: Any = None,
        token_provider: TokenProvider | None = None,
        snapshot_provider: Any = None,
    ):
        fixture = fixture or {}
        self.fixture = fixture
        self.verbose = verbose
        self.transport = transport
        self.token_provider = token_provider
        self.snapshot_provider = snapshot_provider
        self.config = {**DEFAULTS, **(config or fixture.get("config") or {})}
        self.topics = {
            topic["name"]: topic
            for topic in (topics if topics is not None else fixture.get("topics") or [])
        }
        self.rule = rule if rule is not None else fixture.get("rule")
        if rules is None:
            if fixture:
                self.rules = []
            else:
                from .standard_rules import standard_rules

                self.rules = standard_rules()
        else:
            self.rules = list(rules)
        self.protocol_version = PROTOCOL_VERSION
        self.protocol_fingerprint = fingerprint(
            {"version": PROTOCOL_VERSION, "rules": self.rules}
        )
        self.protocol_handlers: list[Callable[[dict], None]] = []
        self.diagnostics_handlers: list[Callable[[dict], None]] = []
        self.system_handlers: list[Callable[[dict], None]] = []

        self.now = 0
        self.timers: list[tuple[int, int, dict]] = []
        self.timer_seq = 0

        self.sent: list[dict] = []
        self.sent_index = 0
        self.request_counter = 0
        self.handle_counter = 0

        self.entries: dict[str, Entry] = {}
        self.pending: dict[str, dict] = {}
        self.handles: dict[str, Handle[Any]] = {}
        self.system_subs: list[dict] = []
        self.protocol: list[dict] = []

        self.state = "idle"
        self.generation = 1
        self.reconnects = 0
        self.reconnect_attempt = 0
        self.reconnect_timer = None

        self.auth_state = "anonymous"
        self.auth_user_id: str | None = None
        self.auth_token: str | None = None
        self.auth_generation = 0

        self.dropped_events = 0
        self.overflow_count = 0
        self.rejected_window_frames = 0
        self.rejected_rows = 0
        self.last_pong_at_ms: int | None = None
        self.last_pong_rtt_ms: int | None = None
        self.last_server_timestamp_ms: int | None = None
        self.liveness_state = "ok"

        self.snapshot_request: dict | None = None
        self.closed = False

    def rule_for(self, topic: str) -> dict | None:
        if self.rule is not None:
            return self.rule
        for rule in self.rules:
            for template in rule.get("topics") or []:
                if topic_matches(template, topic):
                    return rule
        return None

    def on_protocol_event(self, handler: Callable[[dict], None]) -> Callable[[], None]:
        self.protocol_handlers.append(handler)
        return lambda: self.protocol_handlers.remove(handler) if handler in self.protocol_handlers else None

    def on_diagnostics(self, handler: Callable[[dict], None]) -> Callable[[], None]:
        self.diagnostics_handlers.append(handler)
        return lambda: self.diagnostics_handlers.remove(handler) if handler in self.diagnostics_handlers else None

    def on_system_subscription(self, handler: Callable[[dict], None]) -> Callable[[], None]:
        self.system_handlers.append(handler)
        return lambda: self.system_handlers.remove(handler) if handler in self.system_handlers else None

    def emit_protocol(self, event: dict) -> None:
        self.protocol.append(event)
        for handler in list(self.protocol_handlers):
            handler(event)
        diagnostics = self.diagnostics()
        for handler in list(self.diagnostics_handlers):
            handler(diagnostics)

    @property
    def system_subscriptions(self) -> list[dict]:
        return self.system_subs

    def connect(self) -> None:
        self.ensure_open()
        if self.token_provider is not None and self.auth_state == "anonymous":
            token = self._provider_token("connect")
            if token:
                self.auth(token)

    def _provider_token(self, reason: str) -> str | None:
        if self.token_provider is None:
            return None
        token = self.token_provider.get_token(
            {"reason": reason}
        )
        return token if isinstance(token, str) and token else None

    def _drop_pending_auth(self) -> None:
        for key, pending in list(self.pending.items()):
            if pending["kind"] == "auth":
                self.pending.pop(key, None)
                self.cancel_timer(pending["timer"])
        if self.auth_state in ("authenticating", "deauthenticating"):
            self.auth_state = "anonymous"

    # ------------------------------------------------------------------
    # clock
    # ------------------------------------------------------------------
    def set_timer(self, ms: int, callback) -> dict:
        self.timer_seq += 1
        timer = {
            "id": self.timer_seq,
            "at": self.now + max(0, ms),
            "fn": callback,
            "cancelled": False,
        }
        heapq.heappush(self.timers, (timer["at"], timer["id"], timer))
        return timer

    def cancel_timer(self, timer: dict | None) -> None:
        if timer is not None:
            timer["cancelled"] = True

    def advance_time(self, ms: int) -> None:
        self.now += ms
        while self.timers:
            at, _, timer = self.timers[0]
            if timer["cancelled"]:
                heapq.heappop(self.timers)
                continue
            if at > self.now:
                break
            heapq.heappop(self.timers)
            timer["cancelled"] = True
            timer["fn"]()

    # ------------------------------------------------------------------
    # outbound and pending
    # ------------------------------------------------------------------
    def next_request_id(self, kind: str) -> str:
        self.request_counter += 1
        return f"{kind}-{self.request_counter}"

    def next_handle_id(self, topic: str) -> str:
        self.handle_counter += 1
        return f"{topic}#{self.handle_counter}"

    def last_request_id(self) -> str | None:
        for frame in reversed(self.sent):
            if isinstance(frame.get("requestId"), str):
                return frame["requestId"]
        return None

    def send(self, frame: dict) -> None:
        self.sent.append(clone(frame))
        if self.transport is not None:
            self.transport.send(clone(frame))

    def send_command(self, frame: dict, kind: str, extra: dict | None = None) -> tuple[str, dict]:
        extra = dict(extra or {})
        request_id = frame.get("requestId") or self.next_request_id(kind)
        command = {**frame, "requestId": request_id}
        pending = {"kind": kind, "requestId": request_id, "extra": extra, "timer": None}

        def on_timeout() -> None:
            if self.pending.get(request_id) is not pending:
                return
            self.pending.pop(request_id, None)
            if kind == "subscribe":
                entry = extra.get("entry")
                if entry is not None:
                    self.fail_entry(entry, "COMMAND_TIMEOUT")
            if kind == "update_params":
                entry = extra.get("entry")
                if entry is not None:
                    entry.params = extra.get("previous")
                    entry.updating = None

        pending["timer"] = self.set_timer(self.config["commandTimeoutMs"], on_timeout)
        self.pending[request_id] = pending
        self.send(command)
        return request_id, pending

    def send_uncorrelated(self, frame: dict, kind: str, extra: dict | None = None) -> tuple[None, dict]:
        extra = dict(extra or {})
        key = f"{kind}-local-{self.request_counter + 1}"
        self.request_counter += 1
        pending = {"kind": kind, "requestId": None, "localKey": key, "extra": extra, "timer": None}

        def on_timeout() -> None:
            if self.pending.get(key) is not pending:
                return
            self.pending.pop(key, None)
            if kind == "auth":
                self.auth_state = "anonymous"
                self.auth_user_id = None

        pending["timer"] = self.set_timer(self.config["commandTimeoutMs"], on_timeout)
        self.pending[key] = pending
        self.send(frame)
        return None, pending

    # ------------------------------------------------------------------
    # lifecycle
    # ------------------------------------------------------------------
    def ensure_open(self) -> None:
        if self.state in ("idle", "closed"):
            self.state = "open"

    def subscribe(self, step: dict) -> Handle[Any]:
        return self._subscribe(step)

    def subscribe_with_snapshot(
        self,
        step: dict,
        fetch: Any = None,
        *,
        operation_id: str | None = None,
        snapshot_params: dict | None = None,
        select: Any = None,
        retries: int | None = None,
    ) -> Handle[Any]:
        return self._subscribe(
            step,
            {
                "fetch": fetch or self.snapshot_provider,
                "operation_id": operation_id,
                "snapshot_params": snapshot_params,
                "select": select,
                "retries": retries,
            },
        )

    def _subscribe(self, step: dict, bootstrap: dict | None = None) -> Handle[Any]:
        self.ensure_open()
        topic = step["topic"]
        key_params = step.get("keyParams") or {}
        params = step.get("params") or {}
        descriptor = self.topics.get(topic)
        handle = Handle(id=step["id"], topic=topic, key_params=key_params, params=params, session=self)
        if descriptor is None and self.topics:
            self.fail_handle(handle, "PROTOCOL_UNKNOWN_TOPIC", f"unknown topic {topic}")
            self.handles[handle.id] = handle
            return handle
        descriptor = descriptor or {}
        rule = self.rule_for(topic)
        auth_required = descriptor.get("auth") == "required" or (
            descriptor.get("auth") != "none" and (rule or {}).get("auth") == "required"
        )
        if auth_required and self.auth_state != "authenticated":
            self.fail_handle(handle, "AUTH_REQUIRED", f"topic {topic} requires auth")
            self.handles[handle.id] = handle
            return handle

        if bootstrap is not None:
            fetch = bootstrap.get("fetch")
            if not callable(fetch):
                raise AssertionError(f"topic {topic}: snapshot fetch is not configured")
            if rule is None:
                raise AssertionError(f"topic {topic}: no reducer rule to seed")
            if not rule.get("events"):
                raise AssertionError(f"topic {topic}: no reducer operation to seed")
            operation_id = bootstrap.get("operation_id") or (rule.get("resync") or {}).get(
                "operationId"
            )
            if not operation_id:
                raise AssertionError(f"topic {topic}: no snapshot operation")
            bootstrap = {**bootstrap, "operation_id": operation_id}

        logical_key = f"{topic}\u0000{canonical_json(key_params)}"
        entry = self.entries.get(logical_key)
        if entry is None:
            entry = Entry(
                key=logical_key,
                topic=topic,
                key_params=clone(key_params),
                params=clone(params),
                descriptor=descriptor,
                rule=rule,
                routing_topics={topic},
                state=empty_state((rule or {}).get("state", {}).get("kind") or "none"),
                bootstrap=bootstrap,
            )
            self.entries[logical_key] = entry
            request_id, _ = self.send_command(
                {"type": "subscribe", "topic": topic, "params": params},
                "subscribe",
                {"entry": entry},
            )
            entry.request_id = request_id
            entry.pending_request_id = request_id
        elif bootstrap is not None and entry.bootstrap is None:
            raise AssertionError(
                f"topic {topic} is already subscribed without snapshot bootstrap; unsubscribe it first"
            )

        handle.entry = entry
        handle.request_id = entry.request_id
        handle.sub_id = entry.sub_id
        entry.handles.append(handle)
        self.handles[handle.id] = handle

        if entry.error:
            handle.status = "error"
            handle.error = entry.error
        elif (
            entry.ready
            and not entry.bootstrapping
            and (entry.bootstrap is None or entry.bootstrapped)
        ):
            handle.status = "ready"
        return handle

    def make_handle(self, step: dict) -> Handle[Any]:
        return Handle(
            id=step["id"],
            topic=step["topic"],
            key_params=step.get("keyParams") or {},
            params=step.get("params") or {},
        )

    def fail_handle(self, handle: Handle, code: str, message: str) -> None:
        handle.status = "error"
        handle.error = {"code": code, "message": message}

    def fail_entry(self, entry: Entry, code: str) -> None:
        entry.error = {"code": code, "message": code}
        for handle in entry.handles:
            if handle.status == "pending":
                handle.status = "error"
                handle.error = entry.error
        entry.pending_request_id = None
        self.clear_entry_timers(entry)

    def clear_entry_timers(self, entry: Entry) -> None:
        self.cancel_timer(entry.flush_timer)
        entry.flush_timer = None

    def unsubscribe(self, handle_id: str) -> None:
        handle = self.handles.get(handle_id)
        if handle is None or handle.entry is None:
            raise AssertionError(f"unsubscribe: unknown handle {handle_id}")
        entry = handle.entry
        if handle.status == "closed":
            return
        entry.handles.remove(handle)
        handle.status = "closed"
        handle.close_reason = "unsubscribe"
        if entry.handles:
            return
        if not entry.sub_id:
            self.close_entry(entry, "unsubscribe")
            return
        self.send_command(
            {"type": "unsubscribe", "subId": entry.sub_id},
            "unsubscribe",
            {"entry": entry},
        )

    def update_params(self, handle_id: str, params: dict) -> None:
        handle = self.handles.get(handle_id)
        if handle is None or handle.entry is None:
            raise AssertionError(f"updateParams: unknown handle {handle_id}")
        entry = handle.entry
        if not entry.sub_id or entry.updating:
            raise AssertionError("updateParams requires an active, non-updating subscription")
        previous = clone(entry.params)
        entry.params = clone(params)
        request_id, pending = self.send_command(
            {"type": "update_params", "subId": entry.sub_id, "params": clone(params)},
            "update_params",
            {"entry": entry, "previous": previous, "buffer": []},
        )
        entry.updating = {
            "requestId": request_id,
            "pending": pending,
            "buffer": pending["extra"]["buffer"],
            "previous": previous,
        }

    def update_source(self, handle_id: str, source: str, params: dict) -> None:
        handle = self.handles.get(handle_id)
        if handle is None or handle.entry is None:
            raise AssertionError(f"updateSource: unknown handle {handle_id}")
        entry = handle.entry
        if not entry.sub_id:
            raise AssertionError("updateSource requires an active subscription")
        self.send_command(
            {"type": "update_source", "subId": entry.sub_id, "source": source, "params": clone(params)},
            "update_source",
            {"entry": entry},
        )

    def auth(self, token: str) -> None:
        if self.auth_state in ("authenticating", "deauthenticating"):
            raise AssertionError("auth already pending")
        self.auth_state = "authenticating"
        self.send_uncorrelated({"type": "auth", "token": token}, "auth", {"token": token})

    def deauth(self) -> None:
        if self.auth_state != "authenticated":
            raise AssertionError("deauth requires authenticated state")
        self.auth_state = "deauthenticating"
        self.send_command({"type": "unauth"}, "deauth", {})

    def ping(self) -> None:
        self.send_command({"type": "ping"}, "ping", {"sentAt": self.now})

    def close(self) -> None:
        if self.closed:
            return
        self.closed = True
        self.state = "closed"
        for entry in list(self.entries.values()):
            self.close_entry(entry, "session-close")
        for pending in list(self.pending.values()):
            self.cancel_timer(pending["timer"])
        self.pending.clear()
        self.cancel_timer(self.reconnect_timer)
        if self.transport is not None:
            self.transport.close(1000, "session close")

    def close_entry(self, entry: Entry, reason: str) -> None:
        self.clear_entry_timers(entry)
        for handle in entry.handles:
            handle.status = "closed"
            handle.close_reason = reason
            for handler in list(handle.close_handlers):
                handler(reason)
        entry.handles.clear()
        self.entries.pop(entry.key, None)

    # ------------------------------------------------------------------
    # inbound
    # ------------------------------------------------------------------
    def resolve_inbound(self, value: Any) -> Any:
        if isinstance(value, str):
            if value == "$lastRequestId":
                return self.last_request_id()
            if value.startswith("$requestId:"):
                handle = self.handles.get(value[len("$requestId:") :])
                return handle.request_id if handle else None
            if value.startswith("$subId:"):
                handle = self.handles.get(value[len("$subId:") :])
                return handle.entry.sub_id if handle and handle.entry else None
            return value
        if isinstance(value, list):
            return [self.resolve_inbound(item) for item in value]
        if isinstance(value, dict):
            return {key: self.resolve_inbound(item) for key, item in value.items()}
        return value

    def receive(self, inbound: Any) -> None:
        if self.closed:
            return
        max_bytes = int(self.config["maxFrameBytes"])
        max_depth = int(self.config["maxJsonDepth"])
        size: int | None = None
        if isinstance(inbound, (str, bytes, bytearray)):
            size = _frame_size(inbound)
            if size > max_bytes:
                self.emit_protocol(
                    {"type": "frame-too-large", "bytes": size, "limit": max_bytes}
                )
                return
            try:
                inbound = json.loads(inbound)
            except RecursionError:
                self.emit_protocol(
                    {"type": "frame-too-deep", "depth": max_depth + 1, "limit": max_depth}
                )
                return
            except (TypeError, ValueError) as error:
                self.emit_protocol({"type": "malformed", "error": str(error)})
                return
        if exceeds_depth(inbound, max_depth):
            self.emit_protocol(
                {"type": "frame-too-deep", "depth": max_depth + 1, "limit": max_depth}
            )
            return
        if not isinstance(inbound, dict):
            self.emit_protocol({"type": "malformed", "frame": inbound})
            return
        if size is None:
            size = _frame_size(inbound)
            if size > max_bytes:
                self.emit_protocol(
                    {"type": "frame-too-large", "bytes": size, "limit": max_bytes}
                )
                return
        frame = self.resolve_inbound(inbound)
        if self.verbose:
            print(f"  recv {json.dumps(frame, sort_keys=True)}")
        kind = frame.get("type")
        if not isinstance(kind, str):
            self.emit_protocol({"type": "malformed", "frame": frame})
            return
        if kind == "subscribed":
            self.on_subscribed(frame)
        elif kind == "unsubscribed":
            self.on_unsubscribed(frame)
        elif kind == "params_updated":
            self.on_params_updated(frame)
        elif kind == "source_updated":
            self.on_source_updated(frame)
        elif kind == "auth_success":
            self.on_auth_success(frame)
        elif kind == "auth_error":
            self.on_auth_error(frame)
        elif kind == "unauth_success":
            self.on_unauth_success(frame)
        elif kind == "pong":
            self.on_pong(frame)
        elif kind == "error":
            self.on_error(frame)
        elif isinstance(frame.get("topic"), str):
            broadcast = {key: value for key, value in frame.items() if key != "type"}
            broadcast["event"] = frame.get("event", kind)
            self.on_broadcast(broadcast)
        else:
            self.emit_protocol({"type": "unknown-control", "frame": frame})

    def on_subscribed(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is not None and pending["kind"] == "subscribe":
            self.pending.pop(request_id, None)
            self.cancel_timer(pending["timer"])
            entry = pending["extra"]["entry"]
            entry.sub_id = frame.get("subId")
            entry.windows = normalize_windows(frame.get("windows"))
            entry.routing_topics = collect_topics(frame)
            entry.ready = True
            entry.pending_request_id = None
            entry.error = None
            if entry.bootstrap is not None:
                self.start_bootstrap(
                    entry, "reconnect" if entry.bootstrapped else "initial"
                )
            else:
                for handle in entry.handles:
                    handle.request_id = entry.request_id
                    handle.sub_id = entry.sub_id
                    handle.status = "ready"
            return
        topic = self.topics.get(frame.get("topic"))
        if topic and topic.get("authOwned"):
            if not any(sub["subId"] == frame.get("subId") for sub in self.system_subs):
                self.system_subs.append(
                    {
                        "topic": frame.get("topic"),
                        "subId": frame.get("subId"),
                        "routing_topics": collect_topics(frame),
                        "windows": normalize_windows(frame.get("windows")),
                        "handlers": [],
                    }
                )
                for handler in list(self.system_handlers):
                    handler(self.system_subs[-1])
            return
        self.emit_protocol({"type": "unmatched-request-id", "frame": frame})

    def on_unsubscribed(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is None or pending["kind"] != "unsubscribe":
            self.emit_protocol({"type": "unmatched-request-id", "frame": frame})
            return
        self.pending.pop(request_id, None)
        self.cancel_timer(pending["timer"])
        entry = pending["extra"].get("entry")
        if entry is not None:
            self.close_entry(entry, "unsubscribe")

    def on_params_updated(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is None or pending["kind"] != "update_params":
            self.emit_protocol({"type": "unmatched-request-id", "frame": frame})
            return
        self.pending.pop(request_id, None)
        self.cancel_timer(pending["timer"])
        entry = pending["extra"]["entry"]
        entry.windows = normalize_windows(frame.get("windows"))
        entry.updating = None
        for buffered in pending["extra"]["buffer"]:
            if self.accepts_frame(entry, buffered):
                self.apply_and_deliver(entry, buffered)
        pending["extra"]["buffer"].clear()

    def on_source_updated(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is None or pending["kind"] != "update_source":
            self.emit_protocol({"type": "unmatched-request-id", "frame": frame})
            return
        self.pending.pop(request_id, None)
        self.cancel_timer(pending["timer"])
        entry = pending["extra"]["entry"]
        source = frame.get("source") if isinstance(frame.get("source"), str) else "unknown"
        entry.source_states[source] = clone(frame.get("state"))
        self.emit_protocol(
            {"type": "source-updated", "topic": entry.topic, "source": source, "state": frame.get("state")}
        )

    def on_auth_success(self, frame: dict) -> None:
        previous_user_id = self.auth_user_id
        for request_id, pending in list(self.pending.items()):
            if pending["kind"] == "auth":
                self.pending.pop(request_id, None)
                self.cancel_timer(pending["timer"])
                self.auth_token = pending["extra"].get("token")
                break
        self.auth_state = "authenticated"
        self.auth_user_id = frame.get("userId") if isinstance(frame.get("userId"), str) else None
        self.auth_generation += 1
        if previous_user_id is not None and previous_user_id != self.auth_user_id:
            self.emit_protocol(
                {
                    "type": "auth-changed",
                    "previousUserId": previous_user_id,
                    "userId": self.auth_user_id,
                }
            )
            for entry in self.entries.values():
                reset_on = (entry.rule or {}).get("resync", {}).get("resetOn") or []
                if entry.bootstrap is not None and "auth" in reset_on:
                    self.start_bootstrap(entry, "auth")

    def on_auth_error(self, frame: dict) -> None:
        for request_id, pending in list(self.pending.items()):
            if pending["kind"] == "auth":
                self.pending.pop(request_id, None)
                self.cancel_timer(pending["timer"])
                break
        self.auth_state = "anonymous"
        self.auth_user_id = None
        message = frame.get("message")
        self.emit_protocol(
            {
                "type": "auth-error",
                "error": {
                    "code": "AUTH_FAILED",
                    "message": message
                    if isinstance(message, str)
                    else "authentication failed",
                },
            }
        )

    def on_unauth_success(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is not None and pending["kind"] == "deauth":
            self.pending.pop(request_id, None)
            self.cancel_timer(pending["timer"])
        self.auth_state = "anonymous"
        self.auth_user_id = None
        self.auth_token = None
        self.auth_generation += 1
        self.system_subs = []
        for entry in list(self.entries.values()):
            if entry.descriptor.get("auth") == "required":
                self.close_entry(entry, "deauth")

    def on_pong(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is None or pending["kind"] != "ping":
            return
        self.pending.pop(request_id, None)
        self.cancel_timer(pending["timer"])
        self.last_pong_at_ms = self.now
        self.last_pong_rtt_ms = self.now - pending["extra"]["sentAt"]
        timestamp = frame.get("serverTimestampMs")
        if isinstance(timestamp, int):
            self.last_server_timestamp_ms = timestamp
        self.liveness_state = "ok"

    def on_error(self, frame: dict) -> None:
        request_id = frame.get("requestId")
        pending = self.pending.get(request_id) if isinstance(request_id, str) else None
        if pending is not None:
            self.pending.pop(request_id, None)
            self.cancel_timer(pending["timer"])
            code = map_reason(frame.get("reason"))
            if pending["kind"] == "subscribe":
                self.fail_entry(pending["extra"]["entry"], code)
            if pending["kind"] == "update_params":
                entry = pending["extra"]["entry"]
                entry.params = pending["extra"]["previous"]
                entry.updating = None
            return
        topic = frame.get("topic")
        if isinstance(topic, str):
            entry = self.find_entry(topic, frame.get("params"))
            if entry is not None:
                code = map_reason(frame.get("reason"))
                message = frame.get("message", code)
                entry.error = {
                    "code": code,
                    "message": message if isinstance(message, str) else code,
                }
                self.emit_protocol(
                    {"type": "subscription-error", "topic": topic, "error": entry.error}
                )
                if frame.get("reason") in CURSOR_REASONS and self.should_resync(entry, "cursor-error"):
                    self.start_resync(entry, "cursor-error")
                return
        self.emit_protocol({"type": "error", "frame": frame})

    def find_entry(self, topic: str, params: Any) -> Entry | None:
        target = canonical_json(params or {})
        for entry in self.entries.values():
            if entry.topic == topic and canonical_json(entry.params or {}) == target:
                return entry
        return None

    # ------------------------------------------------------------------
    # routing
    # ------------------------------------------------------------------
    def on_broadcast(self, frame: dict) -> None:
        topic = frame.get("topic")
        frame_window_id = window_id_of(frame)
        frame_end_cursor = end_cursor_of(frame)
        system_delivered = self.deliver_to_system_subscriptions(
            frame, topic, frame_window_id, frame_end_cursor
        )
        candidates = []
        for entry in self.entries.values():
            topic_match = topic in entry.routing_topics
            window_match = frame_window_id is not None and any(
                window.get("windowId") == frame_window_id for window in entry.windows.values()
            )
            if topic_match or window_match:
                candidates.append(entry)

        if not candidates:
            if not system_delivered:
                self.emit_protocol({"type": "unknown-topic", "topic": topic, "frame": frame})
            return

        accepted = False
        for entry in candidates:
            if not self.accepts_frame(entry, frame):
                continue
            accepted = True
            if entry.updating:
                entry.updating["pending"]["extra"]["buffer"].append(frame)
                continue
            if entry.resyncing or entry.bootstrapping:
                entry.replay.append(frame)
                continue
            self.enqueue_or_deliver(entry, frame)

        if not accepted:
            self.rejected_window_frames += 1
            self.emit_protocol(
                {
                    "type": "window-mismatch",
                    "topic": topic,
                    "windowId": frame_window_id,
                    "endCursor": frame_end_cursor,
                }
            )

    def deliver_to_system_subscriptions(
        self, frame: dict, topic: Any, window_id: str | None, end_cursor: str | None
    ) -> bool:
        delivered = False
        for subscription in self.system_subs:
            if topic not in subscription.get("routing_topics", set()):
                continue
            if window_id is not None:
                windows = list(subscription.get("windows", {}).values())
                if windows:
                    window = next(
                        (candidate for candidate in windows if candidate.get("windowId") == window_id),
                        None,
                    )
                    if window is None:
                        continue
                    if end_cursor and window.get("endCursor") and end_cursor != window.get("endCursor"):
                        continue
            delivered = True
            event = {
                "topic": topic,
                "event": frame.get("event"),
                "eventType": frame.get("eventType"),
                "data": frame.get("data"),
                "meta": frame.get("meta"),
            }
            for handler in list(subscription.get("handlers", [])):
                handler(clone(event))
        return delivered

    def accepts_frame(self, entry: Entry, frame: dict) -> bool:
        topic = frame.get("topic")
        frame_window_id = window_id_of(frame)
        frame_end_cursor = end_cursor_of(frame)
        topic_match = topic in entry.routing_topics
        if not topic_match:
            if frame_window_id is None:
                return False
            window = next(
                (value for value in entry.windows.values() if value.get("windowId") == frame_window_id),
                None,
            )
            if window is None:
                return False
            if frame_end_cursor and window.get("endCursor") and frame_end_cursor != window.get("endCursor"):
                return False
            return True

        if frame_window_id is None:
            return True
        windows = list(entry.windows.values())
        if not windows:
            return True
        window = next((value for value in windows if value.get("windowId") == frame_window_id), None)
        if window is None:
            return False
        if frame_end_cursor and window.get("endCursor") and frame_end_cursor != window.get("endCursor"):
            return False
        return True

    def enqueue_or_deliver(self, entry: Entry, frame: dict) -> None:
        kind = self.delivery_kind(entry, frame.get("event"))
        rule = entry.rule or {}
        window_ms = (rule.get("delivery") or {}).get("batchWindowMs", self.config["batchWindowMs"])
        if kind == "immediate" or window_ms == 0:
            event = self.apply_and_deliver(entry, frame)
            self.emit_batch(entry, [event])
            return

        key = snapshot_key(entry.rule, frame) if kind == "snapshot" else None
        if key is not None:
            for index, item in enumerate(entry.queue):
                if item.get("kind") == "snapshot" and item.get("snapshot_key") == key:
                    entry.queue[index] = {"frame": frame, "kind": kind, "snapshot_key": key}
                    return

        max_queued = (rule.get("delivery") or {}).get("maxQueuedEvents", self.config["maxQueuedEvents"])
        if len(entry.queue) >= max_queued:
            policy = (rule.get("delivery") or {}).get("overflow", "drop-oldest")
            if policy == "resync":
                self.dropped_events += len(entry.queue)
                self.overflow_count += 1
                entry.queue.clear()
                self.emit_protocol(
                    {"type": "overflow", "topic": entry.topic, "dropped": 0, "policy": policy}
                )
                self.start_resync(entry, "overflow")
                return
            if policy == "drop-newest":
                self.dropped_events += 1
                self.overflow_count += 1
                self.emit_protocol(
                    {"type": "overflow", "topic": entry.topic, "dropped": 1, "policy": policy}
                )
                return
            dropped = entry.queue.pop(0)
            self.dropped_events += 1
            self.overflow_count += 1
            self.emit_protocol(
                {
                    "type": "overflow",
                    "topic": entry.topic,
                    "dropped": 1,
                    "policy": policy,
                    "event": dropped["frame"].get("event"),
                }
            )

        entry.queue.append({"frame": frame, "kind": kind, "snapshot_key": key})
        if entry.flush_timer is None:
            def flush_timer() -> None:
                entry.flush_timer = None
                self.flush_entry(entry)

            entry.flush_timer = self.set_timer(window_ms, flush_timer)

    def delivery_kind(self, entry: Entry, event: str | None) -> str:
        rule = entry.rule or {}
        delivery = rule.get("delivery") or {}
        configured = (delivery.get("events") or {}).get(event or "")
        if configured is not None:
            return configured.get("kind", "ordered")
        return delivery.get("default", "ordered")

    def flush_entry(self, entry: Entry) -> None:
        self.cancel_timer(entry.flush_timer)
        entry.flush_timer = None
        queue = entry.queue
        entry.queue = []
        events = [self.apply_and_deliver(entry, item["frame"]) for item in queue]
        if events:
            self.emit_batch(entry, events)

    def flush_all(self) -> None:
        for entry in self.entries.values():
            self.flush_entry(entry)

    def emit_batch(self, entry: Entry, events: list[dict]) -> None:
        batch = {"events": events, "state": clone(entry.state)}
        for handle in entry.handles:
            for handler in list(handle.batch_handlers):
                handler(batch)

    def apply_and_deliver(self, entry: Entry, frame: dict) -> dict:
        if entry.rule:
            self.apply_rule(entry, frame)
        delivered = {
            "topic": frame.get("topic"),
            "event": frame.get("event"),
            "eventType": frame.get("eventType"),
            "data": frame.get("data"),
            "meta": frame.get("meta"),
        }
        if len(entry.handles) == 1:
            handle = entry.handles[0]
            handle.events.append(delivered)
            for handler in list(handle.event_handlers):
                handler(delivered)
        else:
            for handle in entry.handles:
                handle.events.append(clone(delivered))
                for handler in list(handle.event_handlers):
                    handler(clone(delivered))
        return delivered

    # ------------------------------------------------------------------
    # reducer
    # ------------------------------------------------------------------
    def apply_rule(self, entry: Entry, frame: dict) -> None:
        rule = entry.rule or {}
        state_kind = (rule.get("state") or {}).get("kind") or "none"
        if state_kind == "none":
            return
        for op in rule.get("events") or []:
            if op.get("event") == frame.get("event"):
                self.apply_operation(entry, frame, op)

    def seed_rule_state(self, rule: dict | None, snapshot: Any, select: Any = None) -> Any:
        if not rule:
            return snapshot
        resync = rule.get("resync") or {}
        if callable(select):
            selected = select(snapshot)
        elif resync.get("snapshotSelect"):
            selected = get_path(snapshot, resync["snapshotSelect"])
        else:
            selected = snapshot
        state_kind = (rule.get("state") or {}).get("kind")
        events = rule.get("events") or []
        operation = next((op for op in events if op.get("op") == "replace"), None)
        if operation is None:
            operation = next(
                (
                    op
                    for op in events
                    if op.get("op") in {"prepend", "append", "upsertAt", "upsert", "insert"}
                ),
                None,
            )
        state = empty_state(state_kind)
        if operation is None:
            return state
        seed = Entry(
            key="",
            topic="",
            key_params=None,
            params=None,
            descriptor={},
            rule=rule,
            state=state,
        )
        self.apply_rule(seed, {"event": operation.get("event"), "data": selected})
        return seed.state

    def apply_operation(self, entry: Entry, frame: dict, op: dict) -> None:
        rule = entry.rule or {}
        state = (rule.get("state") or {})
        state_kind = state.get("kind")
        rows_path = op.get("rows") or state.get("rows")
        rows = get_path(frame, rows_path) if rows_path else None

        if op.get("op") == "replace":
            if state_kind == "single":
                entry.state = clone(get_path(frame, op.get("value")))
            elif state_kind == "counter":
                entry.state = clone(get_path(frame, op.get("value")) or {})
            elif state_kind == "page":
                entry.state = {
                    "rows": clone(rows) if isinstance(rows, list) else [],
                    "cursor": clone(get_path(frame, op.get("cursor") or state.get("cursor"))),
                    "nextCursor": clone(
                        get_path(frame, op.get("nextCursor") or state.get("nextCursor"))
                    ),
                    "prevCursor": clone(
                        get_path(frame, op.get("prevCursor") or state.get("prevCursor"))
                    ),
                }
            else:
                entry.state = clone(rows) if isinstance(rows, list) else []
            return

        if op.get("op") == "upsert":
            incoming_rows = rows if isinstance(rows, list) else (
                [get_path(frame, op.get("row"))] if op.get("row") else None
            )
            if not isinstance(incoming_rows, list):
                return
            current = entry.state["rows"] if state_kind == "page" else entry.state
            next_rows = list(current)
            for row in incoming_rows:
                key = row_key(row, rule, op.get("key"))
                index = next(
                    (
                        index
                        for index, item in enumerate(next_rows)
                        if row_key(item, rule, op.get("key")) == key
                    ),
                    -1,
                )
                if key is None:
                    self.rejected_rows += 1
                    continue
                if index >= 0:
                    next_rows[index] = clone(row)
                else:
                    next_rows.insert(0, clone(row))
            if state_kind == "page":
                entry.state["rows"] = next_rows
            else:
                entry.state = next_rows
            return

        if op.get("op") == "insert":
            incoming_rows = rows if isinstance(rows, list) else (
                [get_path(frame, op.get("row"))] if op.get("row") else None
            )
            if not isinstance(incoming_rows, list):
                return
            next_rows = list(entry.state)
            for row in incoming_rows:
                key = row_key(row, rule, op.get("key"))
                if key is None:
                    self.rejected_rows += 1
                    continue
                if any(row_key(item, rule, op.get("key")) == key for item in next_rows):
                    continue
                next_rows.insert(0, clone(row))
            entry.state = next_rows
            return

        if op.get("op") == "remove":
            if not isinstance(rows, list):
                return
            keys = set()
            for row in rows:
                key = row if isinstance(row, str) else row_key(row, rule, op.get("key"))
                if key is not None:
                    keys.add(key)
            current = entry.state["rows"] if state_kind == "page" else entry.state
            next_rows = [row for row in current if row_key(row, rule, op.get("key")) not in keys]
            if state_kind == "page":
                entry.state["rows"] = next_rows
            else:
                entry.state = next_rows
            return

        if op.get("op") == "increment":
            if state_kind != "counter":
                return
            incoming = get_path(frame, op.get("value"))
            if not isinstance(incoming, dict):
                return
            next_state = dict(entry.state or {})
            for field, value in incoming.items():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    next_state[field] = next_state.get(field, 0) + value
                elif isinstance(value, (str, bool)):
                    next_state[field] = value
            entry.state = next_state
            return

        if op.get("op") in ("append", "prepend"):
            if not isinstance(rows, list):
                return
            key = op.get("dedupe") or state.get("key")
            next_rows = list(entry.state)
            if key:
                incoming = {row_key(row, rule, key) for row in rows}
                next_rows = [row for row in next_rows if row_key(row, rule, key) not in incoming]
            if op.get("op") == "prepend":
                next_rows = [clone(row) for row in rows] + next_rows
            else:
                next_rows = next_rows + [clone(row) for row in rows]
            cap = state.get("cap")
            if cap and len(next_rows) > cap:
                next_rows = next_rows[:cap]
            entry.state = next_rows
            return

        if op.get("op") == "upsertAt":
            if not isinstance(rows, list):
                return
            next_rows = list(entry.state)
            time_field = state.get("time") or "time"
            for row in rows:
                time_value = float(get_path(row, time_field))
                index = next(
                    (
                        index
                        for index, item in enumerate(next_rows)
                        if float(get_path(item, time_field)) == time_value
                    ),
                    -1,
                )
                if index >= 0:
                    next_rows[index] = clone(row)
                else:
                    next_rows.append(clone(row))
                    next_rows.sort(key=lambda item: float(get_path(item, time_field)))
            entry.state = next_rows
            return

        if op.get("op") == "patch":
            fields = op.get("fields")
            if state_kind == "page" and op.get("value") and not isinstance(rows, list):
                incoming = get_path(frame, op.get("value"))
                if isinstance(incoming, dict):
                    page = dict(entry.state)
                    page.update(clone(incoming))
                    entry.state = page
                return
            if state_kind in ("collection", "page"):
                if not isinstance(rows, list):
                    return
                target_rows = entry.state["rows"] if state_kind == "page" else entry.state
                for row in rows:
                    key = row_key(row, rule, op.get("key"))
                    index = next(
                        (
                            index
                            for index, item in enumerate(target_rows)
                            if row_key(item, rule, op.get("key")) == key
                        ),
                        -1,
                    )
                    if index < 0:
                        continue
                    patched = dict(target_rows[index])
                    for field, value in row.items():
                        if fields and field not in fields:
                            continue
                        patched[field] = clone(value)
                    target_rows[index] = patched
                if state_kind == "page":
                    entry.state["rows"] = target_rows
                else:
                    entry.state = target_rows
                return
            if state_kind in ("single", "counter"):
                incoming = get_path(frame, op.get("value"))
                if isinstance(incoming, dict):
                    patched = dict(entry.state or {})
                    for field, value in incoming.items():
                        if fields and field not in fields:
                            continue
                        patched[field] = clone(value)
                    entry.state = patched
            return

        if op.get("op") == "cursor":
            if state_kind == "page":
                for name in ("cursor", "nextCursor", "prevCursor"):
                    if op.get(name):
                        entry.state[name] = clone(get_path(frame, op[name]))
            return

        if op.get("op") == "reset":
            entry.state = empty_state(state_kind)

    # ------------------------------------------------------------------
    # resync
    # ------------------------------------------------------------------
    def should_resync(self, entry: Entry, reason: str) -> bool:
        resync = (entry.rule or {}).get("resync") or {}
        return reason in (resync.get("resetOn") or [])

    def start_bootstrap(self, entry: Entry, reason: str) -> None:
        config = entry.bootstrap
        if config is None or entry.bootstrapping:
            return
        entry.bootstrapping = True
        entry.bootstrap_epoch += 1
        epoch = entry.bootstrap_epoch
        entry.replay = []
        operation_id = config.get("operation_id") or (entry.rule.get("resync") or {}).get(
            "operationId"
        )
        snapshot_params = config.get("snapshot_params")
        params = (
            clone(snapshot_params)
            if snapshot_params is not None
            else self.derive_params(entry)
        )
        retries = config.get("retries")
        if retries is None:
            retries = (entry.rule.get("resync") or {}).get("retry", 1)
        attempt = 0
        while True:
            try:
                snapshot = config["fetch"](
                    operation_id,
                    clone(params),
                    {
                        "topic": entry.topic,
                        "subId": entry.sub_id,
                        "keyParams": clone(entry.key_params),
                        "reason": reason,
                    },
                )
                break
            except Exception as error:  # noqa: BLE001 - surfaced as SNAPSHOT_FAILED
                if attempt >= retries:
                    self.fail_bootstrap(entry, epoch, reason, error)
                    return
                attempt += 1

        if self.closed or self.entries.get(entry.key) is not entry:
            return
        if not entry.bootstrapping or entry.bootstrap_epoch != epoch:
            return
        entry.state = self.seed_rule_state(entry.rule, snapshot, config.get("select"))
        replay = entry.replay
        entry.replay = []
        for frame in replay:
            self.apply_and_deliver(entry, frame)
        entry.bootstrapping = False
        entry.bootstrapped = True
        self.emit_protocol(
            {
                "type": "bootstrap",
                "topic": entry.topic,
                "operationId": operation_id,
                "reason": reason,
                "replayed": len(replay),
            }
        )
        for handle in entry.handles:
            handle.status = "ready"

    def fail_bootstrap(self, entry: Entry, epoch: int, reason: str, error: Any) -> None:
        if self.closed or self.entries.get(entry.key) is not entry:
            return
        if not entry.bootstrapping or entry.bootstrap_epoch != epoch:
            return
        replay = entry.replay
        entry.replay = []
        entry.bootstrapping = False
        for frame in replay:
            self.apply_and_deliver(entry, frame)
        failure = {
            "code": "SNAPSHOT_FAILED",
            "message": f"initial snapshot fetch failed: {error}",
        }
        self.emit_protocol(
            {
                "type": "bootstrap-failed",
                "topic": entry.topic,
                "reason": reason,
                "error": failure,
            }
        )
        if not entry.bootstrapped:
            entry.error = failure
            for handle in entry.handles:
                if handle.status == "pending":
                    handle.status = "error"
                    handle.error = failure

    def start_resync(self, entry: Entry, reason: str) -> None:
        if entry.resyncing or entry.bootstrapping:
            return
        entry.resyncing = True
        entry.replay = []
        resync = (entry.rule or {}).get("resync") or {}
        strategy = resync.get("strategy", "resubscribe")
        entry.resync = {"reason": reason, "strategy": strategy, "replayed": 0, "dropped": 0}

        if strategy in ("refetch-then-replay", "drop-and-refetch"):
            if strategy == "drop-and-refetch":
                entry.state = empty_state((entry.rule or {}).get("state", {}).get("kind"))
            self.snapshot_request = {
                "entry": entry,
                "params": self.derive_params(entry),
                "reason": reason,
            }
            return

        if strategy == "reset-only":
            entry.state = empty_state((entry.rule or {}).get("state", {}).get("kind"))
        entry.resyncing = False
        self.emit_resync(entry, reason, strategy, 0, 0)

    def derive_params(self, entry: Entry) -> dict:
        params = clone(entry.params or {})
        for name, source in (((entry.rule or {}).get("resync") or {}).get("paramsFrom") or {}).items():
            if not isinstance(source, str):
                continue
            if source.startswith("state."):
                params[name] = clone(get_path(entry.state, source[len("state.") :]))
            elif source.startswith("params."):
                params[name] = clone(get_path(params, source[len("params.") :]))
            else:
                params[name] = clone(source)
        return params

    def provide_snapshot(self, data: Any) -> None:
        request = self.snapshot_request
        if request is None:
            raise AssertionError("provideSnapshot: no pending snapshot request")
        entry = request["entry"]
        entry.state = self.seed_rule_state(entry.rule, data)
        replay = entry.replay
        entry.replay = []
        for frame in replay:
            self.apply_and_deliver(entry, frame)
        entry.resyncing = False
        entry.resync = None
        self.snapshot_request = None
        self.emit_resync(
            entry,
            request["reason"],
            (entry.rule or {}).get("resync", {}).get("strategy", "resubscribe"),
            len(replay),
            0,
        )

    def emit_resync(
        self, entry: Entry, reason: str, strategy: str, replayed: int, dropped: int
    ) -> None:
        event = {
            "type": "resync",
            "topic": entry.topic,
            "reason": reason,
            "strategy": strategy,
            "replayed": replayed,
            "dropped": dropped,
        }
        entry.last_resync = event
        self.emit_protocol(event)
        for handle in entry.handles:
            for handler in list(handle.resync_handlers):
                handler(event)

    def expect_resync(self, expected: dict) -> None:
        index = next(
            (index for index, event in enumerate(self.protocol) if event.get("type") == "resync"),
            -1,
        )
        if index < 0:
            raise AssertionError("no resync event")
        event = self.protocol.pop(index)
        if expected.get("reason") is not None and event.get("reason") != expected.get("reason"):
            raise AssertionError(f"resync reason {event.get('reason')} != {expected.get('reason')}")
        if expected.get("replayed") is not None and event.get("replayed") != expected.get("replayed"):
            raise AssertionError(f"resync replayed {event.get('replayed')} != {expected.get('replayed')}")
        if expected.get("dropped") is not None and event.get("dropped") != expected.get("dropped"):
            raise AssertionError(f"resync dropped {event.get('dropped')} != {expected.get('dropped')}")

    # ------------------------------------------------------------------
    # reconnect
    # ------------------------------------------------------------------
    def transport_close(self, code: int, reason: str) -> None:
        if self.closed:
            return
        self.state = "reconnecting"
        for entry in self.entries.values():
            entry.ready = False
            if entry.bootstrap is not None:
                entry.bootstrapping = False
                entry.bootstrap_epoch += 1
                entry.replay = []
        self.emit_protocol({"type": "disconnect", "code": code, "reason": reason})
        self.cancel_timer(self.reconnect_timer)

        def reconnect_timer() -> None:
            self.reconnect_timer = None
            self.reconnect()

        self.reconnect_timer = self.set_timer(self.config["reconnectDelayMs"], reconnect_timer)

    def reconnect(self) -> None:
        if self.closed:
            return
        self.generation += 1
        self.reconnects += 1
        self.reconnect_attempt += 1
        self.state = "open"
        self.emit_protocol({"type": "reconnect", "attempt": 1})
        token = self._provider_token("reconnect")
        if token:
            self._drop_pending_auth()
            self.auth(token)
        for entry in self.entries.values():
            if not entry.handles:
                continue
            request_id, _ = self.send_command(
                {"type": "subscribe", "topic": entry.topic, "params": entry.params},
                "subscribe",
                {"entry": entry},
            )
            entry.request_id = request_id
            entry.pending_request_id = request_id
        self.emit_protocol(
            {"type": "reconnected", "attempt": 1, "generation": self.generation}
        )

    # ------------------------------------------------------------------
    # diagnostics and state
    # ------------------------------------------------------------------
    def canonical_state(self, entry: Entry) -> Any:
        state = (entry.rule or {}).get("state") or {}
        kind = state.get("kind") or "none"
        if kind == "collection":
            return sorted(
                clone(entry.state) or [],
                key=lambda row: row_key(row, entry.rule) or "",
            )
        if kind == "timeseries":
            time_field = state.get("time") or "time"
            return sorted(
                clone(entry.state) or [],
                key=lambda row: float(get_path(row, time_field)),
            )
        return clone(entry.state)

    def diagnostics(self) -> dict:
        queue_depth = sum(len(entry.queue) for entry in self.entries.values())
        active = sum(1 for entry in self.entries.values() if entry.sub_id and entry.ready)
        last_resync = next(
            (entry.last_resync for entry in self.entries.values() if entry.last_resync),
            None,
        )
        return {
            "state": self.state,
            "generation": self.generation,
            "protocolVersion": self.protocol_version,
            "protocolFingerprint": self.protocol_fingerprint,
            "protocolFingerprintAlgorithm": "fnv1a64",
            "desiredSubscriptions": len(self.entries),
            "activeSubscriptions": active,
            "pendingCommands": len(self.pending),
            "reconnects": self.reconnects,
            "reconnectAttempt": self.reconnect_attempt,
            "queueDepth": queue_depth,
            "droppedEvents": self.dropped_events,
            "overflowCount": self.overflow_count,
            "rejectedWindowFrames": self.rejected_window_frames,
            "rejectedRows": self.rejected_rows,
            "lastPongAtMs": self.last_pong_at_ms,
            "lastPongRttMs": self.last_pong_rtt_ms,
            "lastServerTimestampMs": self.last_server_timestamp_ms,
            "livenessState": self.liveness_state,
            "authState": self.auth_state,
            "authUserId": self.auth_user_id,
            "authGeneration": self.auth_generation,
            "lastResync": last_resync,
        }


