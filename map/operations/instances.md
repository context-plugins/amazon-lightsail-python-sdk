<!-- Generated file — do not edit; regenerated with the SDK. -->

# Instances — operations

Accessor: `client.instances` · Source: `amazon_lightsail/apis/instances.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instances.attach_instances_to_load_balancer

- **Route**: `POST /#AttachInstancesToLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def attach_instances_to_load_balancer(x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachInstancesToLoadBalancerErrorBody]`
- **Error**: `AttachInstancesToLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailInstancesApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_instances_api.py` |
| `AttachInstancesToLoadBalancerErrorBody` | `amazon_lightsail/errors/attach_instances_to_load_balancer_error.py` |

### client.instances.close_instance_public_ports

- **Route**: `POST /#CloseInstancePublicPorts`
- **Auth**: `sigv4`
- **Signature**: `def close_instance_public_ports(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CloseInstancePublicPortsErrorBody]`
- **Error**: `CloseInstancePublicPortsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCloseInstancePublicPortsOrStr` | `amazon_lightsail/models/enums/x_amz_target_close_instance_public_ports.py` |
| `CloseInstancePublicPortsErrorBody` | `amazon_lightsail/errors/close_instance_public_ports_error.py` |

### client.instances.create_instances

- **Route**: `POST /#CreateInstances`
- **Auth**: `sigv4`
- **Signature**: `def create_instances(x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstancesErrorBody]`
- **Error**: `CreateInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstancesOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_instances.py` |
| `CreateInstancesErrorBody` | `amazon_lightsail/errors/create_instances_error.py` |

### client.instances.create_instances_from_snapshot

- **Route**: `POST /#CreateInstancesFromSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_instances_from_snapshot(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstancesFromSnapshotErrorBody]`
- **Error**: `CreateInstancesFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstancesFromSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_instances_from_snapshot.py` |
| `CreateInstancesFromSnapshotErrorBody` | `amazon_lightsail/errors/create_instances_from_snapshot_error.py` |

### client.instances.delete_instance

- **Route**: `POST /#DeleteInstance`
- **Auth**: `sigv4`
- **Signature**: `def delete_instance(x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceErrorBody]`
- **Error**: `DeleteInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_instance.py` |
| `DeleteInstanceErrorBody` | `amazon_lightsail/errors/delete_instance_error.py` |

### client.instances.detach_instances_from_load_balancer

- **Route**: `POST /#DetachInstancesFromLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def detach_instances_from_load_balancer(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachInstancesFromLoadBalancerErrorBody]`
- **Error**: `DetachInstancesFromLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachInstancesFromLoadBalancerOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_instances_from_load_balancer.py` |
| `DetachInstancesFromLoadBalancerErrorBody` | `amazon_lightsail/errors/detach_instances_from_load_balancer_error.py` |

### client.instances.get_instance

- **Route**: `POST /#GetInstance`
- **Auth**: `sigv4`
- **Signature**: `def get_instance(x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceErrorBody]`
- **Error**: `GetInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance.py` |
| `GetInstanceErrorBody` | `amazon_lightsail/errors/get_instance_error.py` |

### client.instances.get_instance_access_details

- **Route**: `POST /#GetInstanceAccessDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_access_details(x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceAccessDetailsErrorBody]`
- **Error**: `GetInstanceAccessDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceAccessDetailsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_access_details.py` |
| `GetInstanceAccessDetailsErrorBody` | `amazon_lightsail/errors/get_instance_access_details_error.py` |

### client.instances.get_instance_metric_data

- **Route**: `POST /#GetInstanceMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_metric_data(x_amz_target: XAmzTargetGetInstanceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceMetricDataErrorBody]`
- **Error**: `GetInstanceMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_metric_data.py` |
| `GetInstanceMetricDataErrorBody` | `amazon_lightsail/errors/get_instance_metric_data_error.py` |

### client.instances.get_instance_port_states

- **Route**: `POST /#GetInstancePortStates`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_port_states(x_amz_target: XAmzTargetGetInstancePortStatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstancePortStatesErrorBody]`
- **Error**: `GetInstancePortStatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstancePortStatesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_port_states.py` |
| `GetInstancePortStatesErrorBody` | `amazon_lightsail/errors/get_instance_port_states_error.py` |

### client.instances.get_instance_state

- **Route**: `POST /#GetInstanceState`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_state(x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceStateErrorBody]`
- **Error**: `GetInstanceStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceStateOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_state.py` |
| `GetInstanceStateErrorBody` | `amazon_lightsail/errors/get_instance_state_error.py` |

### client.instances.get_instances

- **Route**: `POST /#GetInstances`
- **Auth**: `sigv4`
- **Signature**: `def get_instances(x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstancesErrorBody]`
- **Error**: `GetInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstancesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instances.py` |
| `GetInstancesErrorBody` | `amazon_lightsail/errors/get_instances_error.py` |

### client.instances.open_instance_public_ports

- **Route**: `POST /#OpenInstancePublicPorts`
- **Auth**: `sigv4`
- **Signature**: `def open_instance_public_ports(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OpenInstancePublicPortsErrorBody]`
- **Error**: `OpenInstancePublicPortsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOpenInstancePublicPortsOrStr` | `amazon_lightsail/models/enums/x_amz_target_open_instance_public_ports.py` |
| `OpenInstancePublicPortsErrorBody` | `amazon_lightsail/errors/open_instance_public_ports_error.py` |

### client.instances.put_instance_public_ports

- **Route**: `POST /#PutInstancePublicPorts`
- **Auth**: `sigv4`
- **Signature**: `def put_instance_public_ports(x_amz_target: XAmzTargetPutInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutInstancePublicPortsErrorBody]`
- **Error**: `PutInstancePublicPortsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutInstancePublicPortsOrStr` | `amazon_lightsail/models/enums/x_amz_target_put_instance_public_ports.py` |
| `PutInstancePublicPortsErrorBody` | `amazon_lightsail/errors/put_instance_public_ports_error.py` |

### client.instances.reboot_instance

- **Route**: `POST /#RebootInstance`
- **Auth**: `sigv4`
- **Signature**: `def reboot_instance(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootInstanceErrorBody]`
- **Error**: `RebootInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_reboot_instance.py` |
| `RebootInstanceErrorBody` | `amazon_lightsail/errors/reboot_instance_error.py` |

### client.instances.setup_instance_https

- **Route**: `POST /#SetupInstanceHttps`
- **Auth**: `sigv4`
- **Signature**: `def setup_instance_https(x_amz_target: XAmzTargetSetupInstanceHttpsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetupInstanceHttpsErrorBody]`
- **Error**: `SetupInstanceHttpsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetupInstanceHttpsOrStr` | `amazon_lightsail/models/enums/x_amz_target_setup_instance_https.py` |
| `SetupInstanceHttpsErrorBody` | `amazon_lightsail/errors/setup_instance_https_error.py` |

### client.instances.start_instance

- **Route**: `POST /#StartInstance`
- **Auth**: `sigv4`
- **Signature**: `def start_instance(x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartInstanceErrorBody]`
- **Error**: `StartInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_start_instance.py` |
| `StartInstanceErrorBody` | `amazon_lightsail/errors/start_instance_error.py` |

### client.instances.stop_instance

- **Route**: `POST /#StopInstance`
- **Auth**: `sigv4`
- **Signature**: `def stop_instance(x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopInstanceErrorBody]`
- **Error**: `StopInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_stop_instance.py` |
| `StopInstanceErrorBody` | `amazon_lightsail/errors/stop_instance_error.py` |

### client.instances.update_instance_metadata_options

- **Route**: `POST /#UpdateInstanceMetadataOptions`
- **Auth**: `sigv4`
- **Signature**: `def update_instance_metadata_options(x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInstanceMetadataOptionsErrorBody]`
- **Error**: `UpdateInstanceMetadataOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInstanceMetadataOptionsOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_instance_metadata_options.py` |
| `UpdateInstanceMetadataOptionsErrorBody` | `amazon_lightsail/errors/update_instance_metadata_options_error.py` |

