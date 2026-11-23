# opendex (Python)

One package with the Fern-generated REST client, the realtime WebSocket runtime, and
REST-backed snapshot bootstrap.

## Install

```sh
pip install -e sdks/python
# optional async websockets transport
pip install -e 'sdks/python[websockets]'
```

## Quick start

```python
from opendex import create_opendex_sdk

sdk = create_opendex_sdk(
    base_url="https://api.example.com",
    api_key="api-key",
    token="jwt",
)

# Generated REST client (auth, pagination, typed resources)
profile = sdk.rest.user_v2.user_get_profile()

# Realtime runtime
session = sdk.create_session(rules=sdk.realtime.standard_rules())
session.connect()

swaps = sdk.realtime.bootstrap_token_swaps(
    session,
    {"chain": "SOL", "address": address},
    {"side": "BUY"},
)
```

`create_session` wires `sdk.snapshots` as the default `snapshot_provider`. The snapshot
source resolves the rule's OpenAPI operation id through `REST_OPERATIONS`, maps
`endCursor` to `cursor`, and uses the same base URL, token, API key, headers, and
`httpx.Client` as the REST client.

## Surfaces

- `sdk.rest` — generated REST client (`OpendexApi`)
- `sdk.rest.auth_v2` — challenge, sign-in, refresh, mobile connect
- `sdk.realtime` — `RealtimeSession`, generated topic helpers, rules, bootstrap helpers
- `sdk.snapshots` — REST-backed snapshot source
- `sdk.create_session(...)` — realtime session with snapshots wired

REST resources use Fern cursor pagination (`SyncPager` / `AsyncPager`) where the
OpenAPI declares it.

## Test

```sh
cd sdks/python
PYTHONPATH=. python3 -m unittest discover -s tests/realtime
```

The combined SDK tests require `httpx`; the realtime runtime itself is standard-library
only.
