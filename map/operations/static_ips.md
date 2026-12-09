<!-- Generated file — do not edit; regenerated with the SDK. -->

# StaticIps — operations

Accessor: `client.static_ips` · Source: `amazon_lightsail/apis/static_ips.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.static_ips.allocate_static_ip2

- **Route**: `POST /#AllocateStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def allocate_static_ip2(x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateStaticIp2ErrorBody]`
- **Error**: `AllocateStaticIp2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateStaticIpOrStr` | `amazon_lightsail/models/enums/x_amz_target_allocate_static_ip.py` |
| `AllocateStaticIp2ErrorBody` | `amazon_lightsail/errors/allocate_static_ip2_error.py` |

### client.static_ips.attach_static_ip

- **Route**: `POST /#AttachStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def attach_static_ip(x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachStaticIpErrorBody]`
- **Error**: `AttachStaticIpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailStaticIpsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_static_ips_api.py` |
| `AttachStaticIpErrorBody` | `amazon_lightsail/errors/attach_static_ip_error.py` |

### client.static_ips.detach_static_ip

- **Route**: `POST /#DetachStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def detach_static_ip(x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachStaticIpErrorBody]`
- **Error**: `DetachStaticIpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachStaticIpOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_static_ip.py` |
| `DetachStaticIpErrorBody` | `amazon_lightsail/errors/detach_static_ip_error.py` |

### client.static_ips.get_static_ip

- **Route**: `POST /#GetStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def get_static_ip(x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStaticIpErrorBody]`
- **Error**: `GetStaticIpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStaticIpOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_static_ip.py` |
| `GetStaticIpErrorBody` | `amazon_lightsail/errors/get_static_ip_error.py` |

### client.static_ips.get_static_ips

- **Route**: `POST /#GetStaticIps`
- **Auth**: `sigv4`
- **Signature**: `def get_static_ips(x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStaticIpsErrorBody]`
- **Error**: `GetStaticIpsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStaticIpsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_static_ips.py` |
| `GetStaticIpsErrorBody` | `amazon_lightsail/errors/get_static_ips_error.py` |

### client.static_ips.release_static_ip2

- **Route**: `POST /#ReleaseStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def release_static_ip2(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReleaseStaticIp2ErrorBody]`
- **Error**: `ReleaseStaticIp2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReleaseStaticIpOrStr` | `amazon_lightsail/models/enums/x_amz_target_release_static_ip.py` |
| `ReleaseStaticIp2ErrorBody` | `amazon_lightsail/errors/release_static_ip2_error.py` |

