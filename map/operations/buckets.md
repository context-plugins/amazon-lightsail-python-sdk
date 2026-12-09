<!-- Generated file — do not edit; regenerated with the SDK. -->

# Buckets — operations

Accessor: `client.buckets` · Source: `amazon_lightsail/apis/buckets.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.buckets.create_bucket

- **Route**: `POST /#CreateBucket`
- **Auth**: `sigv4`
- **Signature**: `def create_bucket(x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBucketErrorBody]`
- **Error**: `CreateBucketErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailBucketsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_buckets_api.py` |
| `CreateBucketErrorBody` | `amazon_lightsail/errors/create_bucket_error.py` |

### client.buckets.create_bucket_access_key

- **Route**: `POST /#CreateBucketAccessKey`
- **Auth**: `sigv4`
- **Signature**: `def create_bucket_access_key(x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBucketAccessKeyErrorBody]`
- **Error**: `CreateBucketAccessKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateBucketAccessKeyOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_bucket_access_key.py` |
| `CreateBucketAccessKeyErrorBody` | `amazon_lightsail/errors/create_bucket_access_key_error.py` |

### client.buckets.delete_bucket

- **Route**: `POST /#DeleteBucket`
- **Auth**: `sigv4`
- **Signature**: `def delete_bucket(x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBucketErrorBody]`
- **Error**: `DeleteBucketErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBucketOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_bucket.py` |
| `DeleteBucketErrorBody` | `amazon_lightsail/errors/delete_bucket_error.py` |

### client.buckets.delete_bucket_access_key

- **Route**: `POST /#DeleteBucketAccessKey`
- **Auth**: `sigv4`
- **Signature**: `def delete_bucket_access_key(x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBucketAccessKeyErrorBody]`
- **Error**: `DeleteBucketAccessKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBucketAccessKeyOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_bucket_access_key.py` |
| `DeleteBucketAccessKeyErrorBody` | `amazon_lightsail/errors/delete_bucket_access_key_error.py` |

### client.buckets.get_bucket_access_keys

- **Route**: `POST /#GetBucketAccessKeys`
- **Auth**: `sigv4`
- **Signature**: `def get_bucket_access_keys(x_amz_target: XAmzTargetGetBucketAccessKeysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBucketAccessKeysErrorBody]`
- **Error**: `GetBucketAccessKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBucketAccessKeysOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_bucket_access_keys.py` |
| `GetBucketAccessKeysErrorBody` | `amazon_lightsail/errors/get_bucket_access_keys_error.py` |

### client.buckets.get_bucket_bundles

- **Route**: `POST /#GetBucketBundles`
- **Auth**: `sigv4`
- **Signature**: `def get_bucket_bundles(x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBucketBundlesErrorBody]`
- **Error**: `GetBucketBundlesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBucketBundlesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_bucket_bundles.py` |
| `GetBucketBundlesErrorBody` | `amazon_lightsail/errors/get_bucket_bundles_error.py` |

### client.buckets.get_bucket_metric_data

- **Route**: `POST /#GetBucketMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_bucket_metric_data(x_amz_target: XAmzTargetGetBucketMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBucketMetricDataErrorBody]`
- **Error**: `GetBucketMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBucketMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_bucket_metric_data.py` |
| `GetBucketMetricDataErrorBody` | `amazon_lightsail/errors/get_bucket_metric_data_error.py` |

### client.buckets.get_buckets

- **Route**: `POST /#GetBuckets`
- **Auth**: `sigv4`
- **Signature**: `def get_buckets(x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBucketsErrorBody]`
- **Error**: `GetBucketsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBucketsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_buckets.py` |
| `GetBucketsErrorBody` | `amazon_lightsail/errors/get_buckets_error.py` |

### client.buckets.set_resource_access_for_bucket

- **Route**: `POST /#SetResourceAccessForBucket`
- **Auth**: `sigv4`
- **Signature**: `def set_resource_access_for_bucket(x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetResourceAccessForBucketErrorBody]`
- **Error**: `SetResourceAccessForBucketErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetResourceAccessForBucketOrStr` | `amazon_lightsail/models/enums/x_amz_target_set_resource_access_for_bucket.py` |
| `SetResourceAccessForBucketErrorBody` | `amazon_lightsail/errors/set_resource_access_for_bucket_error.py` |

### client.buckets.update_bucket

- **Route**: `POST /#UpdateBucket`
- **Auth**: `sigv4`
- **Signature**: `def update_bucket(x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBucketErrorBody]`
- **Error**: `UpdateBucketErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBucketOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_bucket.py` |
| `UpdateBucketErrorBody` | `amazon_lightsail/errors/update_bucket_error.py` |

### client.buckets.update_bucket_bundle

- **Route**: `POST /#UpdateBucketBundle`
- **Auth**: `sigv4`
- **Signature**: `def update_bucket_bundle(x_amz_target: XAmzTargetUpdateBucketBundleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBucketBundleErrorBody]`
- **Error**: `UpdateBucketBundleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBucketBundleOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_bucket_bundle.py` |
| `UpdateBucketBundleErrorBody` | `amazon_lightsail/errors/update_bucket_bundle_error.py` |

