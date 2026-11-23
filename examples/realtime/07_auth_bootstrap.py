"""Wallet auth bootstrap: start with no JWT.

Flow:

1. create the SDK with only the API key
2. POST /v2/auth/challenge
3. sign the exact challenge message with an external wallet command
4. POST /v2/auth/signin and receive the JWT
5. reuse the same SDK through a token supplier
6. refresh the JWT and keep using the same SDK

Required environment:

    OPENDEX_BASE_URL
    OPENDEX_API_KEY
    OPENDEX_WALLET_ADDRESS
    OPENDEX_SIGN_COMMAND   executable that accepts the message as argv[1]
                           and prints the signature on stdout

Optional:

    OPENDEX_CHAIN=SOL|RH (default SOL)
    OPENDEX_SIGNATURE_PROTOCOL=solana_legacy|evm_personal_sign

Run:

    pip install -e sdks/python
    PYTHONPATH=sdks/python python3 sdks/python/examples/realtime/07_auth_bootstrap.py
"""

from __future__ import annotations

import os
import subprocess

from opendex import create_opendex_sdk
from opendex.rest import AuthChallengeWeb3Request, Web3SigninRequestOne


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Set {name} before running the auth example.")
    return value


def sign_message(message: str) -> str:
    command = require_env("OPENDEX_SIGN_COMMAND")
    completed = subprocess.run(
        [command, message],
        check=True,
        capture_output=True,
        text=True,
    )
    signature = completed.stdout.strip()
    if not signature:
        raise SystemExit("The signer command returned an empty signature.")
    return signature


def main() -> None:
    base_url = require_env("OPENDEX_BASE_URL")
    api_key = require_env("OPENDEX_API_KEY")
    address = require_env("OPENDEX_WALLET_ADDRESS")
    chain = "RH" if os.environ.get("OPENDEX_CHAIN") == "RH" else "SOL"
    signature_protocol = os.environ.get(
        "OPENDEX_SIGNATURE_PROTOCOL",
        "evm_personal_sign" if chain == "RH" else "solana_legacy",
    )
    if signature_protocol == "solana_siws":
        raise SystemExit(
            "This example covers solana_legacy and evm_personal_sign. "
            "SIWS also needs siws_input/siws_output."
        )

    token: dict[str, str | None] = {"value": None}
    sdk = create_opendex_sdk(
        base_url=base_url,
        api_key=api_key,
        token=lambda: token["value"],
    )

    challenge = sdk.rest.auth_v2.auth_challenge(
        method="web3",
        web3=AuthChallengeWeb3Request(
            address=address,
            chain=chain,
            signature_protocol=signature_protocol,
        ),
    )
    print(f"challenge for {challenge.address} domain={challenge.domain}")
    print("sign this exact message with the wallet:")
    print(challenge.message)

    signature = sign_message(challenge.message)
    signin = sdk.rest.auth_v2.auth_signin(
        method="web3",
        web3=Web3SigninRequestOne(
            address=challenge.address,
            chain=chain,
            chain_id=challenge.chain_id,
            challenge_id=challenge.challenge_id or "",
            domain=challenge.domain,
            message=challenge.message,
            signature=signature,
            signature_protocol=signature_protocol,
        ),
    )

    token["value"] = signin.token
    print(
        f"signed in token={signin.token[:12]}... "
        f"wallets={len(signin.authed_wallets)}"
    )

    # The same SDK now sends the bearer token because the supplier is called per request.
    profile = sdk.rest.user_v2.user_get_profile()
    print(f"authenticated profile {profile.username} ({profile.id})")

    refreshed = sdk.rest.auth_v2.auth_refresh()
    token["value"] = refreshed.token
    print(f"refreshed token={refreshed.token[:12]}...")


if __name__ == "__main__":
    main()
