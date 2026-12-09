<!-- Generated file — do not edit; regenerated with the SDK. -->

# Account — operations

Accessor: `client.account` · Source: `amazon_lightsail/apis/account.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account.create_cloud_formation_stack

- **Route**: `POST /#CreateCloudFormationStack`
- **Auth**: `sigv4`
- **Signature**: `def create_cloud_formation_stack(x_amz_target: XAmzTargetCreateCloudFormationStackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCloudFormationStackErrorBody]`
- **Error**: `CreateCloudFormationStackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCloudFormationStackOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_cloud_formation_stack.py` |
| `CreateCloudFormationStackErrorBody` | `amazon_lightsail/errors/create_cloud_formation_stack_error.py` |

### client.account.create_gui_session_access_details

- **Route**: `POST /#CreateGUISessionAccessDetails`
- **Auth**: `sigv4`
- **Signature**: `def create_gui_session_access_details(x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGuiSessionAccessDetailsErrorBody]`
- **Error**: `CreateGuiSessionAccessDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGuiSessionAccessDetailsOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_gui_session_access_details.py` |
| `CreateGuiSessionAccessDetailsErrorBody` | `amazon_lightsail/errors/create_gui_session_access_details_error.py` |

### client.account.delete_known_host_keys

- **Route**: `POST /#DeleteKnownHostKeys`
- **Auth**: `sigv4`
- **Signature**: `def delete_known_host_keys(x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteKnownHostKeysErrorBody]`
- **Error**: `DeleteKnownHostKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteKnownHostKeysOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_known_host_keys.py` |
| `DeleteKnownHostKeysErrorBody` | `amazon_lightsail/errors/delete_known_host_keys_error.py` |

### client.account.disable_add_on

- **Route**: `POST /#DisableAddOn`
- **Auth**: `sigv4`
- **Signature**: `def disable_add_on(x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableAddOnErrorBody]`
- **Error**: `DisableAddOnErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableAddOnOrStr` | `amazon_lightsail/models/enums/x_amz_target_disable_add_on.py` |
| `DisableAddOnErrorBody` | `amazon_lightsail/errors/disable_add_on_error.py` |

### client.account.enable_add_on

- **Route**: `POST /#EnableAddOn`
- **Auth**: `sigv4`
- **Signature**: `def enable_add_on(x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableAddOnErrorBody]`
- **Error**: `EnableAddOnErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableAddOnOrStr` | `amazon_lightsail/models/enums/x_amz_target_enable_add_on.py` |
| `EnableAddOnErrorBody` | `amazon_lightsail/errors/enable_add_on_error.py` |

### client.account.get_active_names

- **Route**: `POST /#GetActiveNames`
- **Auth**: `sigv4`
- **Signature**: `def get_active_names(x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetActiveNamesErrorBody]`
- **Error**: `GetActiveNamesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetActiveNamesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_active_names.py` |
| `GetActiveNamesErrorBody` | `amazon_lightsail/errors/get_active_names_error.py` |

### client.account.get_cloud_formation_stack_records

- **Route**: `POST /#GetCloudFormationStackRecords`
- **Auth**: `sigv4`
- **Signature**: `def get_cloud_formation_stack_records(x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCloudFormationStackRecordsErrorBody]`
- **Error**: `GetCloudFormationStackRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCloudFormationStackRecordsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_cloud_formation_stack_records.py` |
| `GetCloudFormationStackRecordsErrorBody` | `amazon_lightsail/errors/get_cloud_formation_stack_records_error.py` |

### client.account.get_profile

- **Route**: `POST /#GetProfile`
- **Auth**: `sigv4`
- **Signature**: `def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProfileErrorBody]`
- **Error**: `GetProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProfileOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_profile.py` |
| `GetProfileErrorBody` | `amazon_lightsail/errors/get_profile_error.py` |

### client.account.is_vpc_peered

- **Route**: `POST /#IsVpcPeered`
- **Auth**: `sigv4`
- **Signature**: `def is_vpc_peered(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IsVpcPeeredErrorBody]`
- **Error**: `IsVpcPeeredErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_lightsail/models/enums/x_amz_target.py` |
| `IsVpcPeeredErrorBody` | `amazon_lightsail/errors/is_vpc_peered_error.py` |

### client.account.peer_vpc

- **Route**: `POST /#PeerVpc`
- **Auth**: `sigv4`
- **Signature**: `def peer_vpc(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PeerVpcErrorBody]`
- **Error**: `PeerVpcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPeerVpcOrStr` | `amazon_lightsail/models/enums/x_amz_target_peer_vpc.py` |
| `PeerVpcErrorBody` | `amazon_lightsail/errors/peer_vpc_error.py` |

### client.account.set_ip_address_type

- **Route**: `POST /#SetIpAddressType`
- **Auth**: `sigv4`
- **Signature**: `def set_ip_address_type(x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetIpAddressTypeErrorBody]`
- **Error**: `SetIpAddressTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetIpAddressTypeOrStr` | `amazon_lightsail/models/enums/x_amz_target_set_ip_address_type.py` |
| `SetIpAddressTypeErrorBody` | `amazon_lightsail/errors/set_ip_address_type_error.py` |

### client.account.start_gui_session

- **Route**: `POST /#StartGUISession`
- **Auth**: `sigv4`
- **Signature**: `def start_gui_session(x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartGuiSessionErrorBody]`
- **Error**: `StartGuiSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartGuiSessionOrStr` | `amazon_lightsail/models/enums/x_amz_target_start_gui_session.py` |
| `StartGuiSessionErrorBody` | `amazon_lightsail/errors/start_gui_session_error.py` |

### client.account.stop_gui_session

- **Route**: `POST /#StopGUISession`
- **Auth**: `sigv4`
- **Signature**: `def stop_gui_session(x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopGuiSessionErrorBody]`
- **Error**: `StopGuiSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopGuiSessionOrStr` | `amazon_lightsail/models/enums/x_amz_target_stop_gui_session.py` |
| `StopGuiSessionErrorBody` | `amazon_lightsail/errors/stop_gui_session_error.py` |

### client.account.unpeer_vpc

- **Route**: `POST /#UnpeerVpc`
- **Auth**: `sigv4`
- **Signature**: `def unpeer_vpc(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnpeerVpcErrorBody]`
- **Error**: `UnpeerVpcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnpeerVpcOrStr` | `amazon_lightsail/models/enums/x_amz_target_unpeer_vpc.py` |
| `UnpeerVpcErrorBody` | `amazon_lightsail/errors/unpeer_vpc_error.py` |

