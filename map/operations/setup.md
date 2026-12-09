<!-- Generated file — do not edit; regenerated with the SDK. -->

# Setup — operations

Accessor: `client.setup` · Source: `amazon_lightsail/apis/setup.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.setup.get_setup_history

- **Route**: `POST /#GetSetupHistory`
- **Auth**: `sigv4`
- **Signature**: `def get_setup_history(x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSetupHistoryErrorBody]`
- **Error**: `GetSetupHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailSetupApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_setup_api.py` |
| `GetSetupHistoryErrorBody` | `amazon_lightsail/errors/get_setup_history_error.py` |

