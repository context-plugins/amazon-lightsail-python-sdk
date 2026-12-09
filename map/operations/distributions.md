<!-- Generated file — do not edit; regenerated with the SDK. -->

# Distributions — operations

Accessor: `client.distributions` · Source: `amazon_lightsail/apis/distributions.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.distributions.attach_certificate_to_distribution2

- **Route**: `POST /#AttachCertificateToDistribution`
- **Auth**: `sigv4`
- **Signature**: `def attach_certificate_to_distribution2(x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachCertificateToDistribution2ErrorBody]`
- **Error**: `AttachCertificateToDistribution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAttachCertificateToDistributionOrStr` | `amazon_lightsail/models/enums/x_amz_target_attach_certificate_to_distribution.py` |
| `AttachCertificateToDistribution2ErrorBody` | `amazon_lightsail/errors/attach_certificate_to_distribution2_error.py` |

### client.distributions.create_distribution

- **Route**: `POST /#CreateDistribution`
- **Auth**: `sigv4`
- **Signature**: `def create_distribution(x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDistributionErrorBody]`
- **Error**: `CreateDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailDistributionsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_distributions_api.py` |
| `CreateDistributionErrorBody` | `amazon_lightsail/errors/create_distribution_error.py` |

### client.distributions.delete_distribution

- **Route**: `POST /#DeleteDistribution`
- **Auth**: `sigv4`
- **Signature**: `def delete_distribution(x_amz_target: XAmzTargetDeleteDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDistributionErrorBody]`
- **Error**: `DeleteDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDistributionOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_distribution.py` |
| `DeleteDistributionErrorBody` | `amazon_lightsail/errors/delete_distribution_error.py` |

### client.distributions.detach_certificate_from_distribution2

- **Route**: `POST /#DetachCertificateFromDistribution`
- **Auth**: `sigv4`
- **Signature**: `def detach_certificate_from_distribution2(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachCertificateFromDistribution2ErrorBody]`
- **Error**: `DetachCertificateFromDistribution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachCertificateFromDistributionOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_certificate_from_distribution.py` |
| `DetachCertificateFromDistribution2ErrorBody` | `amazon_lightsail/errors/detach_certificate_from_distribution2_error.py` |

### client.distributions.get_distribution_bundles

- **Route**: `POST /#GetDistributionBundles`
- **Auth**: `sigv4`
- **Signature**: `def get_distribution_bundles(x_amz_target: XAmzTargetGetDistributionBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDistributionBundlesErrorBody]`
- **Error**: `GetDistributionBundlesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDistributionBundlesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_distribution_bundles.py` |
| `GetDistributionBundlesErrorBody` | `amazon_lightsail/errors/get_distribution_bundles_error.py` |

### client.distributions.get_distribution_latest_cache_reset

- **Route**: `POST /#GetDistributionLatestCacheReset`
- **Auth**: `sigv4`
- **Signature**: `def get_distribution_latest_cache_reset(x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDistributionLatestCacheResetErrorBody]`
- **Error**: `GetDistributionLatestCacheResetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDistributionLatestCacheResetOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_distribution_latest_cache_reset.py` |
| `GetDistributionLatestCacheResetErrorBody` | `amazon_lightsail/errors/get_distribution_latest_cache_reset_error.py` |

### client.distributions.get_distribution_metric_data

- **Route**: `POST /#GetDistributionMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_distribution_metric_data(x_amz_target: XAmzTargetGetDistributionMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDistributionMetricDataErrorBody]`
- **Error**: `GetDistributionMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDistributionMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_distribution_metric_data.py` |
| `GetDistributionMetricDataErrorBody` | `amazon_lightsail/errors/get_distribution_metric_data_error.py` |

### client.distributions.get_distributions

- **Route**: `POST /#GetDistributions`
- **Auth**: `sigv4`
- **Signature**: `def get_distributions(x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDistributionsErrorBody]`
- **Error**: `GetDistributionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDistributionsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_distributions.py` |
| `GetDistributionsErrorBody` | `amazon_lightsail/errors/get_distributions_error.py` |

### client.distributions.reset_distribution_cache

- **Route**: `POST /#ResetDistributionCache`
- **Auth**: `sigv4`
- **Signature**: `def reset_distribution_cache(x_amz_target: XAmzTargetResetDistributionCacheOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetDistributionCacheErrorBody]`
- **Error**: `ResetDistributionCacheErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResetDistributionCacheOrStr` | `amazon_lightsail/models/enums/x_amz_target_reset_distribution_cache.py` |
| `ResetDistributionCacheErrorBody` | `amazon_lightsail/errors/reset_distribution_cache_error.py` |

### client.distributions.update_distribution

- **Route**: `POST /#UpdateDistribution`
- **Auth**: `sigv4`
- **Signature**: `def update_distribution(x_amz_target: XAmzTargetUpdateDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDistributionErrorBody]`
- **Error**: `UpdateDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDistributionOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_distribution.py` |
| `UpdateDistributionErrorBody` | `amazon_lightsail/errors/update_distribution_error.py` |

### client.distributions.update_distribution_bundle

- **Route**: `POST /#UpdateDistributionBundle`
- **Auth**: `sigv4`
- **Signature**: `def update_distribution_bundle(x_amz_target: XAmzTargetUpdateDistributionBundleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDistributionBundleErrorBody]`
- **Error**: `UpdateDistributionBundleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDistributionBundleOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_distribution_bundle.py` |
| `UpdateDistributionBundleErrorBody` | `amazon_lightsail/errors/update_distribution_bundle_error.py` |

