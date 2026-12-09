<!-- Generated file — do not edit; regenerated with the SDK. -->

# Keypairs — operations

Accessor: `client.keypairs` · Source: `amazon_lightsail/apis/keypairs.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keypairs.create_key_pair

- **Route**: `POST /#CreateKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def create_key_pair(x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateKeyPairErrorBody]`
- **Error**: `CreateKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailKeypairsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_keypairs_api.py` |
| `CreateKeyPairErrorBody` | `amazon_lightsail/errors/create_key_pair_error.py` |

### client.keypairs.delete_key_pair

- **Route**: `POST /#DeleteKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def delete_key_pair(x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteKeyPairErrorBody]`
- **Error**: `DeleteKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteKeyPairOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_key_pair.py` |
| `DeleteKeyPairErrorBody` | `amazon_lightsail/errors/delete_key_pair_error.py` |

### client.keypairs.download_default_key_pair

- **Route**: `POST /#DownloadDefaultKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def download_default_key_pair(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DownloadDefaultKeyPairErrorBody]`
- **Error**: `DownloadDefaultKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDownloadDefaultKeyPairOrStr` | `amazon_lightsail/models/enums/x_amz_target_download_default_key_pair.py` |
| `DownloadDefaultKeyPairErrorBody` | `amazon_lightsail/errors/download_default_key_pair_error.py` |

### client.keypairs.get_key_pair

- **Route**: `POST /#GetKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def get_key_pair(x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyPairErrorBody]`
- **Error**: `GetKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKeyPairOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_key_pair.py` |
| `GetKeyPairErrorBody` | `amazon_lightsail/errors/get_key_pair_error.py` |

### client.keypairs.get_key_pairs

- **Route**: `POST /#GetKeyPairs`
- **Auth**: `sigv4`
- **Signature**: `def get_key_pairs(x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyPairsErrorBody]`
- **Error**: `GetKeyPairsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKeyPairsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_key_pairs.py` |
| `GetKeyPairsErrorBody` | `amazon_lightsail/errors/get_key_pairs_error.py` |

### client.keypairs.import_key_pair

- **Route**: `POST /#ImportKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def import_key_pair(x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportKeyPairErrorBody]`
- **Error**: `ImportKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportKeyPairOrStr` | `amazon_lightsail/models/enums/x_amz_target_import_key_pair.py` |
| `ImportKeyPairErrorBody` | `amazon_lightsail/errors/import_key_pair_error.py` |

