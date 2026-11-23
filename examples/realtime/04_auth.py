"""Auth lifecycle.

Run:

    PYTHONPATH=sdks/python python3 \
        sdks/python/examples/realtime/04_auth.py
"""

from __future__ import annotations

from opendex.realtime import RealtimeSession, standard_rules

session = RealtimeSession(rules=standard_rules())
session.connect()

# Manual token auth. The send is fire-and-forget; auth_state moves to
# authenticated when auth_success arrives.
session.auth("jwt-token")
session.receive({"type": "auth_success", "userId": "user-1"})
print("after auth", session.auth_state, session.auth_user_id)

# Or let the session fetch tokens on connect/reconnect:
#   RealtimeSession(token_provider=TokenStore(), ...)

session.deauth()
unauth = session.sent[-1]
session.receive({"type": "unauth_success", "requestId": unauth["requestId"]})
print("after deauth", session.auth_state)
session.close()
