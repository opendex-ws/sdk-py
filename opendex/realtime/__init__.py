"""Native Python runtime for the OpenDEX realtime contract."""

__version__ = "0.1.0"

from . import topics_generated as _topics_generated
from . import types_generated as _types_generated
from .runtime import (
    DEFAULTS,
    Entry,
    Handle,
    RealtimeBatch,
    RealtimeEvent,
    RealtimeSession,
    TokenProvider,
    topic_matches,
)
from .errors import RealtimeError
from .standard_rules import STANDARD_RULES, standard_rules
from .topics_generated import *  # noqa: F401,F403
from .transport import (
    AsyncTransport,
    AsyncWebsocketsTransport,
    Transport,
    WebsocketsTransport,
    run_async_transport,
    run_transport,
)
from .types_generated import *  # noqa: F401,F403
from .types_generated import TopicEvent, TopicParams

__all__ = list(
    dict.fromkeys(
        [
            "DEFAULTS",
            "Entry",
            "Handle",
            "RealtimeBatch",
            "RealtimeEvent",
            "RealtimeError",
            "RealtimeSession",
            "STANDARD_RULES",
            "TokenProvider",
            "TopicEvent",
            "TopicParams",
            "Transport",
            "AsyncTransport",
            "AsyncWebsocketsTransport",
            "WebsocketsTransport",
            "run_async_transport",
            "run_transport",
            "standard_rules",
            "subscribe_peg_prices",
            "subscribe_scanner_tokens",
            "subscribe_token_holders",
            "subscribe_token_swaps",
            "topic_matches",
            *_types_generated.__all__,
            *_topics_generated.__all__,
        ]
    )
)
