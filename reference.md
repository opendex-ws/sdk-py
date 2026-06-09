# Reference
## Account v2
<details><summary><code>client.account_v2.<a href="src/drakula_trade/account_v2/client.py">account_get_wallets</a>() -> WalletsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.account_v2.account_get_wallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_v2.<a href="src/drakula_trade/account_v2/client.py">account_update_wallet_selected</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.account_v2.account_update_wallet_selected(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
    selected=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Chain
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` — Wallet address
    
</dd>
</dl>

<dl>
<dd>

**selected:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Autobuy v2
<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_list_bots</a>() -> typing.List[AutobuyBotResponse]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_list_bots()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_create_bot</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, CreateChainConfig, SwapAmountType_Native, PrioritySettings, V2PositionRequest, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_create_bot(
    auto_buy_type="ALGO",
    chain_configs=[
        CreateChainConfig(
            amount=SwapAmountType_Native(
                amount="1000000000000000000",
            ),
            chain="ETH",
            priority_settings=PrioritySettings(
                buy_gas_price_type="LOW",
                sell_gas_price_type="LOW",
                transaction_transport="MEMPOOL",
            ),
            wallet_address="So11111111111111111111111111111111111111112",
        )
    ],
    identifier="identifier",
    position=V2PositionRequest(
        buy_gas_price_type="LOW",
        sell_gas_price_type="LOW",
        sell_targets=[
            V2SellTargetType_Multiple(
                multiple=2,
                percentage=10,
            )
        ],
        transaction_transport="MEMPOOL",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**auto_buy_type:** `V2TokenCallType` 
    
</dd>
</dl>

<dl>
<dd>

**chain_configs:** `typing.List[CreateChainConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — Caller ID from /v2/callers/* endpoints matching the autoBuyType
    
</dd>
</dl>

<dl>
<dd>

**position:** `V2PositionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_bot</a>(...) -> AutobuyBotResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_bot(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_delete_bot</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_delete_bot(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_update_chain_config</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_update_chain_config(
    bot_id="botId",
    chain="ETH",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**priority_settings:** `typing.Optional[PartialChainAutoBuyPrioritySettings]` 
    
</dd>
</dl>

<dl>
<dd>

**swap_amount:** `typing.Optional[SwapAmountType]` 
    
</dd>
</dl>

<dl>
<dd>

**wallet_address:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_update_position</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_update_position(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `PartialPosition` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_bot_stats</a>(...) -> AutobuyBotDetailedStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_bot_stats(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_update_bot_status</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_update_bot_status(
    bot_id="botId",
    is_active=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**is_active:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_update_stop_loss</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_update_stop_loss(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateStopLossRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_add_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_add_target(
    bot_id="botId",
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_delete_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_delete_target(
    bot_id="botId",
    target_id="targetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_update_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_update_target(
    bot_id="botId",
    target_id="targetId",
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_bot_active_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_bot_active_trades(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_bot_completed_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_bot_completed_trades(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_stats</a>() -> BotStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_stats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_all_active_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_all_active_trades()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autobuy_v2.<a href="src/drakula_trade/autobuy_v2/client.py">autobuy_get_all_completed_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.autobuy_v2.autobuy_get_all_completed_trades()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Callers v2
<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_list_builtin</a>(...) -> PaginatedBuiltinCallerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_list_builtin()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_leaderboard</a>(...) -> PaginatedLeaderboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a ranked list of callers with their trading performance stats (win rate, returns, top calls, win distribution).

Covers all caller types: built-in callers, user-connected Telegram chats, custom user lists, and copytrade wallets.

## Filters
- **`filter`** (required): `TOP` returns the best-performing callers globally. `NEW` returns recently added callers. `ACTIVE` returns callers that have an active autobuy/copytrade bot.
- **`sources`**: Restrict results to specific caller types. Omit to include all types.
- **`timeframe`**: Limit stats to calls made within this many days (1, 3, 7, or 30).
- **`builtinOnly`**: When `true`, returns only built-in callers. Authenticated users can use this to get the same global leaderboard that unauthenticated users see. When `false` or omitted, authenticated users see their own callers.

## Authentication
- All filters work without auth — unauthenticated requests always return built-in callers only.
- `NEW` and `ACTIVE` filters require authentication to see user-specific callers.
- Authenticated users can pass `builtinOnly=true` to any filter to get built-in callers instead of their own.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_leaderboard(
    filter="TOP",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `LeaderboardFilter` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**sources:** `typing.Optional[typing.Union[CallerSource, typing.Sequence[CallerSource]]]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[LeaderboardSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_desc:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**timeframe:** `typing.Optional[LeaderboardTimeframe]` 
    
</dd>
</dl>

<dl>
<dd>

**min_winrate:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_winrate:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_calls:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_calls:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_performance_score:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_performance_score:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**builtin_only:** `typing.Optional[bool]` 

When `true`, returns only built-in callers regardless of authentication (`builtinOnly` in the API).
This lets authenticated users access the same global leaderboard that unauthenticated users see.
When `false` or omitted, authenticated users see their own callers (Telegram connections, user lists, copytrade wallets, etc.).
Unauthenticated requests always return built-in callers regardless of this flag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_list_senders</a>(...) -> PaginatedCallerSenderResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_list_senders()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_list_telegram_chats</a>(...) -> PaginatedTelegramChatCallerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_list_telegram_chats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_list_user_lists</a>(...) -> PaginatedUserListCallerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_list_user_lists()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.callers_v2.<a href="src/drakula_trade/callers_v2/client.py">callers_list_wallets</a>(...) -> PaginatedWalletCallerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.callers_v2.callers_list_wallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Copytrade v2
<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_list_bots</a>() -> typing.List[CopytradeBotResponse]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_list_bots()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_create_bot</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2CopyTradeAmountType_Fixed, SwapAmountType_Native, V2PositionRequest, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_create_bot(
    amount=V2CopyTradeAmountType_Fixed(
        amount=SwapAmountType_Native(
            amount="1000000000000000000",
        ),
    ),
    chain="ETH",
    copy_wallet_id="copyWalletId",
    position=V2PositionRequest(
        buy_gas_price_type="LOW",
        sell_gas_price_type="LOW",
        sell_targets=[
            V2SellTargetType_Multiple(
                multiple=2,
                percentage=10,
            )
        ],
        transaction_transport="MEMPOOL",
    ),
    wallet_address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount:** `V2CopyTradeAmountType` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**copy_wallet_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**position:** `V2PositionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**wallet_address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_bot</a>(...) -> CopytradeBotResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_bot(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_delete_bot</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_delete_bot(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_update_amount</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2CopyTradeAmountType_Fixed, SwapAmountType_Native

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_update_amount(
    bot_id="botId",
    amount=V2CopyTradeAmountType_Fixed(
        amount=SwapAmountType_Native(
            amount="1000000000000000000",
        ),
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `V2CopyTradeAmountType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_update_position</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_update_position(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `PartialPosition` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_bot_stats</a>(...) -> CopytradeBotDetailedStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_bot_stats(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_update_bot_status</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_update_bot_status(
    bot_id="botId",
    is_active=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**is_active:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_update_stop_loss</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_update_stop_loss(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateStopLossRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_add_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_add_target(
    bot_id="botId",
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_delete_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_delete_target(
    bot_id="botId",
    target_id="targetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_update_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_update_target(
    bot_id="botId",
    target_id="targetId",
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_bot_active_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_bot_active_trades(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_bot_completed_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_bot_completed_trades(
    bot_id="botId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bot_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_stats</a>() -> BotStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_stats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_all_active_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_all_active_trades()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_get_all_completed_trades</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_get_all_completed_trades()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_list_wallets</a>() -> typing.List[CopyWalletResponse]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_list_wallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_add_wallet</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_add_wallet(
    address="So11111111111111111111111111111111111111112",
    chain="ETH",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_bulk_add_wallets</a>(...) -> BulkAddResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, WalletEntry

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_bulk_add_wallets(
    chain="ETH",
    wallets=[
        WalletEntry(
            address="So11111111111111111111111111111111111111112",
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.List[WalletEntry]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.copytrade_v2.<a href="src/drakula_trade/copytrade_v2/client.py">copytrade_remove_wallet</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.copytrade_v2.copytrade_remove_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Pages v2
<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_autobots</a>() -> AutobotsPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the user's autobuy and copytrade bots, aggregate stats per bot, source catalogs for bot creation (built-in callers, Telegram chats, user lists, tracked wallets), connected wallets, copy wallets, and the first page of active/completed positions across all bots of each type. All queries run concurrently. Requires authentication. Each field is nullable. Use `/v2/autobuy` and `/v2/copytrade` endpoints for bot management and position pagination.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_autobots()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_memepool</a>() -> MemepoolPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the first page of each bonding-curve phase (new, graduating, graduated) concurrently. Each field is nullable. Use `/v2/scanner/trenches?phase=...` for pagination within a specific phase.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_memepool()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_scanner</a>() -> ScannerPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the first page of each scanner tab (new, hot, volume, gainers) using default filters. All four queries execute concurrently. Each field is nullable — if one tab fails, the others still return. Use `/v2/scanner` endpoints for custom filters or pagination.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_scanner()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_terminal</a>(...) -> TerminalPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregates token info, stats, trades, traders, holders, candles, dev tokens, safety, and caller signals into a single response. Each field is nullable — individual sub-call failures do not fail the entire request. Designed for initial page load; use the dedicated `/v2/token` endpoints for subsequent pagination or filter changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_terminal(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Blockchain network (e.g. solana)
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` — Token contract address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_trading</a>() -> TradingPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the first page of active and completed trades, the user's trade config presets, the default trade config (if set), settings, and connected wallets. All queries run concurrently. Requires authentication. Each field is nullable. The `defaultTradeConfig` is the preset used as fallback when buying without explicit `configId` or `position`. Use `/v2/trade` endpoints for pagination or token-specific filtering.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_trading()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_user</a>() -> UserPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregates profile (stats, PnL, rank), wallets, favourites, trade config presets, settings, referral code, commission summary, fee rates for all chains (ETH, SOL, BASE, BSC), Telegram login status, and Telegram chats into a single response. Requires authentication. Each field is nullable — individual sub-call failures do not fail the entire request. Use the dedicated endpoints for pagination, mutations, or per-resource actions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_user()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_wallet</a>() -> WalletPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the authenticated user's connected wallets with per-token balances, the aggregate total value across all wallets, referral commission withdraw destinations (current + legacy fee balances merged), and fee rates for all supported chains. All sub-queries run concurrently. Requires authentication.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_wallet()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_wallet_connect</a>(...) -> WalletPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticates via a Solana signed message by forwarding the request to the auth-backend (`POST /auth/login-sol-legacy` with `x-org-id` from the gateway). On success, returns the JWT `token` along with the same wallet page payload as `GET /v2/pages/wallet`: connected wallets with balances, aggregate `totalValueUsd`, referral commission `withdrawDestinations`, and per-chain fee rates. 

The `x-org-id` header is injected by the gateway based on the request domain — the frontend does not need to send it explicitly.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_wallet_connect(
    address="address",
    signature="signature",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**address:** `str` — Base58-encoded Solana public key.
    
</dd>
</dl>

<dl>
<dd>

**signature:** `str` — Base58-encoded detached signature of the challenge message.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pages_v2.<a href="src/drakula_trade/pages_v2/client.py">pages_watchlist</a>() -> WatchlistPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the watchlist feed for each tab (callers, copy-trade, telegram, user-list), the source catalogs for picker UIs (built-in callers, Telegram chats, user lists, tracked wallets), and the user's Telegram login status. All queries run concurrently. Each field is nullable. Unauthenticated requests receive only `callers` and `builtinCallers`. Use `/v2/watchlist` and `/v2/callers` endpoints for pagination or filtering.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pages_v2.pages_watchlist()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Referral v2
<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_cashback</a>(...) -> WithdrawResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_cashback(
    address="So11111111111111111111111111111111111111112",
    chain="ETH",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `WithdrawRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_get_code</a>() -> ReferralCodeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_get_code()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_get_commissions</a>(...) -> PaginatedCommissionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_get_commissions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_get_commissions_summary</a>() -> CommissionSummaryResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_get_commissions_summary()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_get_fee_rate</a>(...) -> FeeRateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_get_fee_rate(
    chain="ETH",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_get_referrer</a>() -> ReferrerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_get_referrer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_set_referrer</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_set_referrer(
    code="code",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_resolve_code</a>(...) -> ResolvedReferralResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_resolve_code(
    code="code",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.referral_v2.<a href="src/drakula_trade/referral_v2/client.py">referral_withdraw</a>(...) -> WithdrawResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.referral_v2.referral_withdraw(
    address="So11111111111111111111111111111111111111112",
    chain="ETH",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `WithdrawRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scanner v2
<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_list</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_gainers</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_gainers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_hot</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_hot()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_new</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_new()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_search</a>(...) -> SearchResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_search(
    q="q",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_trenches</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns bonding-curve (meme) tokens filtered by lifecycle phase. Any supplied filter parameter overrides the phase default for that field. Forced parameters cannot be overridden.

**Platform defaults (all phases, overridable):** `platforms=PUMPFUN&platforms=MOONSHOT&platforms=RAYDIUM_LAUNCH&platforms=METEORA_BONDING_CURVE&platforms=FOURMEME_V2&platforms=LETS_BONK&platforms=BELIEVE&platforms=BAGS`

***

**`new`** — Newly created bonding-curve tokens.
| Param | Value | Forced? |
|---|---|---|
| `rankBy` | `age` | yes |
| `orderBy` | `desc` | yes |

***

**`graduating`** — Tokens approaching graduation.
| Param | Value | Forced? |
|---|---|---|
| `rankBy` | `migration` | yes |
| `orderBy` | `desc` | yes |
| `hideBondingCurveGraduated` | `true` | yes |
| `maxAgeHours` | `24` | no |
| `minTxns1h` | `1` | no |
| `minBuys1h` | `1` | no |
| `minVolume1h` | `10` | no |

***

**`graduated`** — Recently graduated tokens (must have migrated from a bonding curve).
| Param | Value | Forced? |
|---|---|---|
| `rankBy` | `age` | yes |
| `orderBy` | `desc` | yes |
| `hideBondingCurve` | `true` | yes |
| `requireGraduated` | `true` | yes |
| `maxAgeHours` | `24` | no |
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_trenches(
    phase="new",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phase:** `TrenchesPhase` — Bonding-curve lifecycle phase (required)
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scanner_v2.<a href="src/drakula_trade/scanner_v2/client.py">scanner_volume</a>(...) -> ScannerResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.scanner_v2.scanner_volume()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**rank_by:** `typing.Optional[RankBy]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[OrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**time_frame:** `typing.Optional[TimeFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**platforms:** `typing.Optional[typing.Union[DexFilter, typing.Sequence[DexFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**dex_paid:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**freeze_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**mint_authority_disabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_renounced:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_verified:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lp_locked:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_honeypot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**not_proxy:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_bonding_curve_graduated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_dev_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_wallet_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_tx_percent:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_market_cap:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_liquidity:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_age_hours:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buy_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sell_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_transfer_tax:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns5m:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns1h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns6h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_txns24h:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_volume24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change5m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change1h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change6h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_change24h:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**has_website:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_twitter:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_telegram:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discord:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**has_any_social:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_snipers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_bundlers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_insiders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_traders:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sniper_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_sniper_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by snipers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_bundler_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_bundler_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by bundlers (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_insider_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_insider_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by insiders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_trader_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_trader_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by traders (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_dev_holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_dev_holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by the dev wallet (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**min_top10holding_pct:** `typing.Optional[float]` — Minimum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**max_top10holding_pct:** `typing.Optional[float]` — Maximum percentage of total supply held by top 10 wallets (0.00–100.00).
    
</dd>
</dl>

<dl>
<dd>

**callers:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**algos:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_connections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**telegram_senders:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 
    
</dd>
</dl>

<dl>
<dd>

**wallets:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**min_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_call_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Telegram v2
<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_list_chats</a>() -> TelegramChatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_list_chats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_sync_chats</a>() -> TelegramChatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_sync_chats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_set_chat_enabled</a>(...) -> SetEnabledResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_set_chat_enabled(
    chat_id=1000000,
    enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chat_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_get_filter</a>(...) -> FilterResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_get_filter(
    chat_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chat_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_update_filter</a>(...) -> UpdateFilterResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_update_filter(
    chat_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chat_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**bot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**forwarded:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**pinned:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**reply:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**senders:** `typing.Optional[typing.List[SenderEntry]]` 
    
</dd>
</dl>

<dl>
<dd>

**topics:** `typing.Optional[typing.List[TopicEntry]]` 
    
</dd>
</dl>

<dl>
<dd>

**users:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_chat_participants</a>(...) -> ParticipantsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_chat_participants(
    chat_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chat_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_chat_topics</a>(...) -> TopicsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_chat_topics(
    chat_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chat_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_login</a>(...) -> LoginResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_login(
    phone_number="phoneNumber",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone_number:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_login_status</a>() -> LoginStatusResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_login_status()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_verify_login</a>(...) -> LoginResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_verify_login(
    code="code",
    phone_number="phoneNumber",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cloud_password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.telegram_v2.<a href="src/drakula_trade/telegram_v2/client.py">telegram_logout</a>() -> LogoutResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.telegram_v2.telegram_logout()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Token v2
<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Proxied token image with CDN fallback chain. Responses are cached for 10 minutes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_image(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Chain name
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` — Token contract address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_multi</a>(...) -> MultiTokenResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, MultiTokenLookup

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_multi(
    tokens=[
        MultiTokenLookup(
            address="address",
            chain="ETH",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tokens:** `typing.List[MultiTokenLookup]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_overview</a>(...) -> TokenInfoResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_overview(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_calls</a>(...) -> TokenCallsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_calls(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Blockchain
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` — Token or pair address
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_candles</a>(...) -> CandlesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_candles(
    chain="ETH",
    address="address",
    frame="1s",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**frame:** `CandleFrame` 
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**marketcap:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_dev_tokens</a>(...) -> DevTokensResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_dev_tokens(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_holders</a>(...) -> HoldersResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_holders(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_pairs</a>(...) -> PairsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_pairs(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_safety</a>(...) -> SafetyResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_safety(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_stats</a>(...) -> StandaloneStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_stats(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_traders</a>(...) -> TradersResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_traders(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `typing.Optional[TradersTimeRange]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token_v2.<a href="src/drakula_trade/token_v2/client.py">token_trades</a>(...) -> TradesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.token_v2.token_trades(
    chain="ETH",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[SwapType]` 
    
</dd>
</dl>

<dl>
<dd>

**min_usd:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_usd:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**maker:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_outlier:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Trade v2
<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_list_active</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_list_active(
    token="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_list_completed</a>(...) -> PaginatedTradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_list_completed(
    token="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `typing.Optional[SupportedChainName]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_create_buy</a>(...) -> TradeIdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_create_buy(
    chain="ETH",
    token_address="So11111111111111111111111111111111111111112",
    wallet_address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Target blockchain
    
</dd>
</dl>

<dl>
<dd>

**token_address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**wallet_address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[SwapAmountType]` 
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `typing.Optional[str]` — ID of a saved trade config preset. Mutually exclusive with `position`. The config's position settings are used and cannot be overridden; pass `amount` to override the config's default buy amount.
    
</dd>
</dl>

<dl>
<dd>

**is_dca:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**order_setting:** `typing.Optional[V2OrderSetting]` 
    
</dd>
</dl>

<dl>
<dd>

**position:** `typing.Optional[V2PositionRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_get_fee_estimate</a>(...) -> FeeEstimateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_get_fee_estimate(
    chain="ETH",
    type="LOW",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Target blockchain
    
</dd>
</dl>

<dl>
<dd>

**type:** `GasPriceType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_create_sell</a>(...) -> TradeIdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, CreateSellType_FromTrade

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_create_sell(
    chain="ETH",
    sell_type=CreateSellType_FromTrade(
        percent_of_trade="1234567890.123456789",
        trade_id=1000000,
    ),
    token_address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Target blockchain
    
</dd>
</dl>

<dl>
<dd>

**sell_type:** `CreateSellType` 
    
</dd>
</dl>

<dl>
<dd>

**token_address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**execution_settings:** `typing.Optional[SellExecutionSettings]` 
    
</dd>
</dl>

<dl>
<dd>

**wallet_address:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_get</a>(...) -> TradeResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_get(
    trade_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_abort</a>(...) -> TradeIdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_abort(
    trade_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_dismiss</a>(...) -> TradeIdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_dismiss(
    trade_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_update_position</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_update_position(
    trade_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `PartialPosition` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_update_stop_loss</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_update_stop_loss(
    trade_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateStopLossRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_add_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_add_target(
    trade_id=1000000,
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_delete_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_delete_target(
    trade_id=1000000,
    target_id="targetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.trade_v2.<a href="src/drakula_trade/trade_v2/client.py">trade_update_target</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2SellTargetType_Multiple

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.trade_v2.trade_update_target(
    trade_id=1000000,
    target_id="targetId",
    request=V2SellTargetType_Multiple(
        multiple=2,
        percentage=10,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trade_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `V2SellTargetType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## User List v2
<details><summary><code>client.user_list_v2.<a href="src/drakula_trade/user_list_v2/client.py">user_list_list</a>(...) -> PaginatedUserListResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_list_v2.user_list_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_list_v2.<a href="src/drakula_trade/user_list_v2/client.py">user_list_create</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, TokenFilter

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_list_v2.user_list_create(
    filter=TokenFilter(),
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateUserListRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_list_v2.<a href="src/drakula_trade/user_list_v2/client.py">user_list_update</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, TokenFilter

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_list_v2.user_list_update(
    id="id",
    filter=TokenFilter(),
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateUserListRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_list_v2.<a href="src/drakula_trade/user_list_v2/client.py">user_list_delete</a>(...) -> IdResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_list_v2.user_list_delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## User v2
<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_favourites</a>(...) -> PaginatedFavouriteResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_favourites()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_add_favourite</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_add_favourite(
    chain="ETH",
    token_address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**token_address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_remove_favourite</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_remove_favourite(
    chain="ETH",
    token_address="tokenAddress",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` — Chain
    
</dd>
</dl>

<dl>
<dd>

**token_address:** `str` — Token address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_followers</a>(...) -> PaginatedProfileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_followers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_following</a>(...) -> PaginatedProfileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_following()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_profile</a>() -> ProfileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_profile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_upload_profile_picture</a>(...) -> ProfilePictureResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_upload_profile_picture(
    image_data="imageData",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**image_data:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_search</a>(...) -> typing.List[ProfileResponse]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_search()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_settings</a>() -> SettingsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_update_settings</a>(...) -> SettingsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, UserSettings

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_update_settings(
    settings=UserSettings(
        anonymous=True,
        show_fees=True,
        show_in_fiat=True,
        use_dca=True,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settings:** `UserSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_stats</a>() -> TradeStatsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_stats()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_trade_configs</a>() -> TradeConfigsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_trade_configs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_create_trade_config</a>(...) -> V2TradeConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new trade config preset. Max 10 configs per user. If `default` is `true`, any existing default config is automatically cleared first (only one default allowed). The default config is used as fallback when buying without explicit `configId` or `position`. Returns 409 if the name is already taken or the config limit is reached.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi, V2TradeConfig

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_create_trade_config(
    data=V2TradeConfig(),
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `V2TradeConfig` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**default:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_default_trade_config</a>() -> V2TradeConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the trade config marked as `default: true`, if one exists. The default config is used as a fallback when creating a buy order via `POST /v2/trade/{chain}/buy` without an explicit `configId` or `position`. Only one config can be the default at a time — setting a new default automatically clears the previous one. Returns 404 if no default is set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_default_trade_config()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_update_trade_config</a>(...) -> V2TradeConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing trade config. All fields are optional — only provided fields are changed. If `default` is set to `true`, any existing default config is automatically cleared first (only one default allowed). Setting `default` to `false` removes the default designation from this config.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_update_trade_config(
    config_id="configId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — Trade config ID
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[V2TradeConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**default:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_delete_trade_config</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_delete_trade_config(
    config_id="configId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — Trade config ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_transaction_errors</a>(...) -> PaginatedTransactionErrorResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_transaction_errors()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**bot_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bot_type:** `typing.Optional[BotType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_set_username</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_set_username(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_get_profile_by_id</a>(...) -> ProfileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_get_profile_by_id(
    id_or_username="idOrUsername",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_or_username:** `str` — User ID or username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_follow</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_follow(
    user_id="userId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — User ID to follow
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_v2.<a href="src/drakula_trade/user_v2/client.py">user_unfollow</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.user_v2.user_unfollow(
    user_id="userId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — User ID to unfollow
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Wallet v2
<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">wallet_leaderboard</a>(...) -> LeaderboardResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.wallet_leaderboard(
    time_range="ONE_DAY",
    chain="ETH",
    wallet_address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**time_range:** `WalletTimeRange` 
    
</dd>
</dl>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_pnl:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_pnl:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_win_rate:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**max_win_rate:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**min_buys:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_buys:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_sells:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_sells:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**min_last_swap_minutes_ago:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_last_swap_minutes_ago:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**wallet_address:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">wallet_overview</a>(...) -> WalletOverviewResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.wallet_overview(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
    time_range="ONE_DAY",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `WalletTimeRange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">wallet_swaps</a>(...) -> PaginatedWalletSwapResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.wallet_swaps(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">v2wallet_tokens</a>(...) -> WalletTokensResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.v2wallet_tokens(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
    time_range="ONE_HOUR",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `TokenTimeRange` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**is_active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">wallet_token_pnl</a>(...) -> WalletTokenPnlDetailResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.wallet_token_pnl(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
    token="So11111111111111111111111111111111111111112",
    time_range="ONE_HOUR",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `TokenTimeRange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet_v2.<a href="src/drakula_trade/wallet_v2/client.py">wallet_token_swaps</a>(...) -> PaginatedTokenSwapResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.wallet_v2.wallet_token_swaps(
    chain="ETH",
    address="So11111111111111111111111111111111111111112",
    token="So11111111111111111111111111111111111111112",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chain:** `SupportedChainName` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `Address` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Watchlist v2
<details><summary><code>client.watchlist_v2.<a href="src/drakula_trade/watchlist_v2/client.py">watchlist_get_builtin_calls</a>(...) -> WatchlistCallResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.watchlist_v2.watchlist_get_builtin_calls(
    min_price="1234567890.123456789",
    max_price="1234567890.123456789",
    min_multiplier="1234567890.123456789",
    max_multiplier="1234567890.123456789",
    min_marketcap="1234567890.123456789",
    max_marketcap="1234567890.123456789",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**caller_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**min_multiplier:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_multiplier:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**min_marketcap:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_marketcap:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**chains:** `typing.Optional[typing.Union[SupportedChainName, typing.Sequence[SupportedChainName]]]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor_timestamp:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**swap_type:** `typing.Optional[SwapType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.watchlist_v2.<a href="src/drakula_trade/watchlist_v2/client.py">watchlist_get_calls</a>(...) -> WatchlistCallResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from drakula_trade import DrakulaTradeApi

client = DrakulaTradeApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.watchlist_v2.watchlist_get_calls(
    watchlist_type="TELEGRAM_CONNECTION",
    min_price="1234567890.123456789",
    max_price="1234567890.123456789",
    min_multiplier="1234567890.123456789",
    max_multiplier="1234567890.123456789",
    min_marketcap="1234567890.123456789",
    max_marketcap="1234567890.123456789",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**watchlist_type:** `WatchlistType` — Source type to filter by
    
</dd>
</dl>

<dl>
<dd>

**caller_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_price:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**min_multiplier:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_multiplier:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**min_marketcap:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**max_marketcap:** `typing.Optional[StringEncodedDecimal]` 
    
</dd>
</dl>

<dl>
<dd>

**chains:** `typing.Optional[typing.Union[SupportedChainName, typing.Sequence[SupportedChainName]]]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor_timestamp:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**swap_type:** `typing.Optional[SwapType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

