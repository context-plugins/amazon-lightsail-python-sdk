<!-- Generated file — do not edit; regenerated with the SDK. -->

# Blueprints — operations

Accessor: `client.blueprints` · Source: `amazon_lightsail/apis/blueprints.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.blueprints.get_blueprints

- **Route**: `POST /#GetBlueprints`
- **Auth**: `sigv4`
- **Signature**: `def get_blueprints(x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBlueprintsErrorBody]`
- **Error**: `GetBlueprintsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailBlueprintsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_blueprints_api.py` |
| `GetBlueprintsErrorBody` | `amazon_lightsail/errors/get_blueprints_error.py` |

