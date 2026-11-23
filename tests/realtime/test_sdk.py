from __future__ import annotations

import asyncio
import unittest

try:
    import httpx
    from opendex import create_opendex_sdk, create_opendex_sdk_async
except ImportError:  # pragma: no cover - optional dependency in minimal envs
    httpx = None  # type: ignore[assignment]
    create_opendex_sdk = None  # type: ignore[assignment]
    create_opendex_sdk_async = None  # type: ignore[assignment]

ADDRESS = "So11111111111111111111111111111111111111112"


@unittest.skipUnless(httpx is not None, "httpx is not installed")
class CombinedSdkTests(unittest.TestCase):
    def test_rest_snapshot_and_realtime_bootstrap(self) -> None:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(200, json={"swaps": [{"id": "snap-1"}]})

        client = httpx.Client(transport=httpx.MockTransport(handler))
        sdk = create_opendex_sdk(
            base_url="https://api.test",
            api_key="key",
            token="jwt",
            client=client,
        )
        session = sdk.create_session(
            rules=sdk.realtime.standard_rules(),
            topics=[{"name": f"token:SOL:{ADDRESS}:swaps", "auth": "none"}],
        )
        session.connect()
        handle = sdk.realtime.bootstrap_token_swaps(
            session,
            {"chain": "SOL", "address": ADDRESS},
            {},
        )
        subscribe = session.sent[-1]
        session.receive(
            {
                "type": "subscribed",
                "topic": subscribe["topic"],
                "subId": "s-1",
                "requestId": subscribe["requestId"],
            }
        )

        self.assertEqual(handle.status, "ready")
        self.assertEqual(handle.snapshot(), [{"id": "snap-1"}])
        self.assertEqual(len(requests), 1)
        self.assertEqual(
            str(requests[0].url),
            f"https://api.test/v2/token/SOL/{ADDRESS}/swaps",
        )
        self.assertEqual(requests[0].headers["Authorization"], "Bearer jwt")
        self.assertEqual(requests[0].headers["X-API-Key"], "key")

    def test_exact_wallet_withdrawal_preserves_decimal_amount(self) -> None:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(
                200,
                json={
                    "transactionToSign": "tx",
                    "sourceAddress": ADDRESS,
                    "signatureModel": "server",
                },
            )

        client = httpx.Client(transport=httpx.MockTransport(handler))
        sdk = create_opendex_sdk(
            base_url="https://api.test",
            api_key="key",
            token="jwt",
            client=client,
        )
        prepared = sdk.prepare_wallet_withdrawal_exact(
            amount="0.123456789012345678",
            chain="RH",
            destination_address=ADDRESS,
            withdraw_native=True,
        )

        self.assertEqual(prepared.transaction_to_sign, "tx")
        self.assertEqual(len(requests), 1)
        self.assertEqual(str(requests[0].url), "https://api.test/v2/user/wallets/withdraw")
        self.assertEqual(requests[0].headers["Authorization"], "Bearer jwt")
        self.assertEqual(requests[0].headers["X-API-Key"], "key")
        self.assertIn(b'"amount": 0.123456789012345678', requests[0].content)
        self.assertNotIn(b"__OPENDEX_EXACT_AMOUNT__", requests[0].content)
        self.assertNotIn(b'"amount": "', requests[0].content)

    def test_exact_token_withdrawal_uses_token_address(self) -> None:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(
                200,
                json={
                    "transactionToSign": "tx",
                    "sourceAddress": ADDRESS,
                    "signatureModel": "server",
                },
            )

        client = httpx.Client(transport=httpx.MockTransport(handler))
        sdk = create_opendex_sdk(base_url="https://api.test", client=client)
        sdk.prepare_wallet_withdrawal_exact(
            amount="1.25",
            chain="SOL",
            destination_address=ADDRESS,
            token_address=ADDRESS,
        )

        self.assertIn(b'"tokenAddress"', requests[0].content)
        self.assertNotIn(b'"withdrawNative"', requests[0].content)

    def test_exact_wallet_withdrawal_rejects_float_shape(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            raise AssertionError("request should not be sent")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        sdk = create_opendex_sdk(base_url="https://api.test", client=client)
        with self.assertRaises(ValueError):
            sdk.prepare_wallet_withdrawal_exact(
                amount="1e-9",
                chain="SOL",
                destination_address=ADDRESS,
                withdraw_native=True,
            )

    def test_async_facade_prepares_exact_withdrawal(self) -> None:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(
                200,
                json={
                    "transactionToSign": "tx",
                    "sourceAddress": ADDRESS,
                    "signatureModel": "server",
                },
            )

        async def run() -> None:
            client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
            sdk = create_opendex_sdk_async(base_url="https://api.test", client=client)
            prepared = await sdk.prepare_wallet_withdrawal_exact(
                amount="0.123456789012345678",
                chain="RH",
                destination_address=ADDRESS,
                withdraw_native=True,
            )
            self.assertEqual(prepared.transaction_to_sign, "tx")
            await client.aclose()

        asyncio.run(run())
        self.assertEqual(len(requests), 1)
        self.assertIn(b'"amount": 0.123456789012345678', requests[0].content)

    def test_scanner_snapshot_uses_json_body(self) -> None:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(200, json={"tokens": [], "stats": {}})

        client = httpx.Client(transport=httpx.MockTransport(handler))
        sdk = create_opendex_sdk(base_url="https://api.test", client=client)
        result = sdk.snapshots(
            "scanner_tokens",
            {"view": "new", "timeFrame": "1H", "endCursor": "c1"},
            {"topic": "scanner:tokens", "keyParams": {}, "reason": "initial"},
        )

        self.assertEqual(result, {"tokens": [], "stats": {}})
        self.assertEqual(str(requests[0].url), "https://api.test/v2/scanner/tokens")
        self.assertEqual(requests[0].method, "POST")
        self.assertEqual(
            requests[0].content,
            b'{"view":"new","timeFrame":"1H","cursor":"c1"}',
        )


if __name__ == "__main__":
    unittest.main()
