<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoadBalancers — operations

Accessor: `client.load_balancers` · Source: `amazon_lightsail/apis/load_balancers.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.load_balancers.attach_instances_to_load_balancer2

- **Route**: `POST /#AttachInstancesToLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def attach_instances_to_load_balancer2(x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachInstancesToLoadBalancer2ErrorBody]`
- **Error**: `AttachInstancesToLoadBalancer2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAttachInstancesToLoadBalancerOrStr` | `amazon_lightsail/models/enums/x_amz_target_attach_instances_to_load_balancer.py` |
| `AttachInstancesToLoadBalancer2ErrorBody` | `amazon_lightsail/errors/attach_instances_to_load_balancer2_error.py` |

### client.load_balancers.create_load_balancer

- **Route**: `POST /#CreateLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def create_load_balancer(x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoadBalancerErrorBody]`
- **Error**: `CreateLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailLoadBalancersApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_load_balancers_api.py` |
| `CreateLoadBalancerErrorBody` | `amazon_lightsail/errors/create_load_balancer_error.py` |

### client.load_balancers.delete_load_balancer

- **Route**: `POST /#DeleteLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def delete_load_balancer(x_amz_target: XAmzTargetDeleteLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoadBalancerErrorBody]`
- **Error**: `DeleteLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLoadBalancerOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_load_balancer.py` |
| `DeleteLoadBalancerErrorBody` | `amazon_lightsail/errors/delete_load_balancer_error.py` |

### client.load_balancers.detach_instances_from_load_balancer2

- **Route**: `POST /#DetachInstancesFromLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def detach_instances_from_load_balancer2(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachInstancesFromLoadBalancer2ErrorBody]`
- **Error**: `DetachInstancesFromLoadBalancer2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachInstancesFromLoadBalancerOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_instances_from_load_balancer.py` |
| `DetachInstancesFromLoadBalancer2ErrorBody` | `amazon_lightsail/errors/detach_instances_from_load_balancer2_error.py` |

### client.load_balancers.get_load_balancer

- **Route**: `POST /#GetLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def get_load_balancer(x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoadBalancerErrorBody]`
- **Error**: `GetLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoadBalancerOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_load_balancer.py` |
| `GetLoadBalancerErrorBody` | `amazon_lightsail/errors/get_load_balancer_error.py` |

### client.load_balancers.get_load_balancer_metric_data

- **Route**: `POST /#GetLoadBalancerMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_load_balancer_metric_data(x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoadBalancerMetricDataErrorBody]`
- **Error**: `GetLoadBalancerMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoadBalancerMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_load_balancer_metric_data.py` |
| `GetLoadBalancerMetricDataErrorBody` | `amazon_lightsail/errors/get_load_balancer_metric_data_error.py` |

### client.load_balancers.get_load_balancer_tls_policies

- **Route**: `POST /#GetLoadBalancerTlsPolicies`
- **Auth**: `sigv4`
- **Signature**: `def get_load_balancer_tls_policies(x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoadBalancerTlsPoliciesErrorBody]`
- **Error**: `GetLoadBalancerTlsPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoadBalancerTlsPoliciesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_load_balancer_tls_policies.py` |
| `GetLoadBalancerTlsPoliciesErrorBody` | `amazon_lightsail/errors/get_load_balancer_tls_policies_error.py` |

### client.load_balancers.get_load_balancers

- **Route**: `POST /#GetLoadBalancers`
- **Auth**: `sigv4`
- **Signature**: `def get_load_balancers(x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoadBalancersErrorBody]`
- **Error**: `GetLoadBalancersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoadBalancersOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_load_balancers.py` |
| `GetLoadBalancersErrorBody` | `amazon_lightsail/errors/get_load_balancers_error.py` |

### client.load_balancers.update_load_balancer_attribute

- **Route**: `POST /#UpdateLoadBalancerAttribute`
- **Auth**: `sigv4`
- **Signature**: `def update_load_balancer_attribute(x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLoadBalancerAttributeErrorBody]`
- **Error**: `UpdateLoadBalancerAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLoadBalancerAttributeOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_load_balancer_attribute.py` |
| `UpdateLoadBalancerAttributeErrorBody` | `amazon_lightsail/errors/update_load_balancer_attribute_error.py` |

