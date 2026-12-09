<!-- Generated file — do not edit; regenerated with the SDK. -->

# Regions — operations

Accessor: `client.regions` · Source: `amazon_lightsail/apis/regions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.regions.get_regions

- **Route**: `POST /#GetRegions`
- **Auth**: `sigv4`
- **Signature**: `def get_regions(x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRegionsErrorBody]`
- **Error**: `GetRegionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailRegionsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_regions_api.py` |
| `GetRegionsErrorBody` | `amazon_lightsail/errors/get_regions_error.py` |

