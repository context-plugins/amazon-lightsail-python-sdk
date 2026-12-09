<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_lightsail/apis/operations.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.allocate_static_ip

- **Route**: `POST /#AllocateStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def allocate_static_ip(x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateStaticIpErrorBody]`
- **Error**: `AllocateStaticIpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailOperationsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_operations_api.py` |
| `AllocateStaticIpErrorBody` | `amazon_lightsail/errors/allocate_static_ip_error.py` |

### client.operations.close_instance_public_ports2

- **Route**: `POST /#CloseInstancePublicPorts`
- **Auth**: `sigv4`
- **Signature**: `def close_instance_public_ports2(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CloseInstancePublicPorts2ErrorBody]`
- **Error**: `CloseInstancePublicPorts2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCloseInstancePublicPortsOrStr` | `amazon_lightsail/models/enums/x_amz_target_close_instance_public_ports.py` |
| `CloseInstancePublicPorts2ErrorBody` | `amazon_lightsail/errors/close_instance_public_ports2_error.py` |

### client.operations.copy_snapshot

- **Route**: `POST /#CopySnapshot`
- **Auth**: `sigv4`
- **Signature**: `def copy_snapshot(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopySnapshotErrorBody]`
- **Error**: `CopySnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCopySnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_copy_snapshot.py` |
| `CopySnapshotErrorBody` | `amazon_lightsail/errors/copy_snapshot_error.py` |

### client.operations.download_default_key_pair2

- **Route**: `POST /#DownloadDefaultKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def download_default_key_pair2(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DownloadDefaultKeyPair2ErrorBody]`
- **Error**: `DownloadDefaultKeyPair2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDownloadDefaultKeyPairOrStr` | `amazon_lightsail/models/enums/x_amz_target_download_default_key_pair.py` |
| `DownloadDefaultKeyPair2ErrorBody` | `amazon_lightsail/errors/download_default_key_pair2_error.py` |

### client.operations.get_operation

- **Route**: `POST /#GetOperation`
- **Auth**: `sigv4`
- **Signature**: `def get_operation(x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOperationErrorBody]`
- **Error**: `GetOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOperationOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_operation.py` |
| `GetOperationErrorBody` | `amazon_lightsail/errors/get_operation_error.py` |

### client.operations.get_operations

- **Route**: `POST /#GetOperations`
- **Auth**: `sigv4`
- **Signature**: `def get_operations(x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOperationsErrorBody]`
- **Error**: `GetOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOperationsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_operations.py` |
| `GetOperationsErrorBody` | `amazon_lightsail/errors/get_operations_error.py` |

### client.operations.get_operations_for_resource

- **Route**: `POST /#GetOperationsForResource`
- **Auth**: `sigv4`
- **Signature**: `def get_operations_for_resource(x_amz_target: XAmzTargetGetOperationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOperationsForResourceErrorBody]`
- **Error**: `GetOperationsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOperationsForResourceOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_operations_for_resource.py` |
| `GetOperationsForResourceErrorBody` | `amazon_lightsail/errors/get_operations_for_resource_error.py` |

### client.operations.is_vpc_peered2

- **Route**: `POST /#IsVpcPeered`
- **Auth**: `sigv4`
- **Signature**: `def is_vpc_peered2(x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IsVpcPeered2ErrorBody]`
- **Error**: `IsVpcPeered2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetIsVpcPeeredOrStr` | `amazon_lightsail/models/enums/x_amz_target_is_vpc_peered.py` |
| `IsVpcPeered2ErrorBody` | `amazon_lightsail/errors/is_vpc_peered2_error.py` |

### client.operations.open_instance_public_ports2

- **Route**: `POST /#OpenInstancePublicPorts`
- **Auth**: `sigv4`
- **Signature**: `def open_instance_public_ports2(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OpenInstancePublicPorts2ErrorBody]`
- **Error**: `OpenInstancePublicPorts2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOpenInstancePublicPortsOrStr` | `amazon_lightsail/models/enums/x_amz_target_open_instance_public_ports.py` |
| `OpenInstancePublicPorts2ErrorBody` | `amazon_lightsail/errors/open_instance_public_ports2_error.py` |

### client.operations.peer_vpc2

- **Route**: `POST /#PeerVpc`
- **Auth**: `sigv4`
- **Signature**: `def peer_vpc2(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PeerVpc2ErrorBody]`
- **Error**: `PeerVpc2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPeerVpcOrStr` | `amazon_lightsail/models/enums/x_amz_target_peer_vpc.py` |
| `PeerVpc2ErrorBody` | `amazon_lightsail/errors/peer_vpc2_error.py` |

### client.operations.reboot_instance2

- **Route**: `POST /#RebootInstance`
- **Auth**: `sigv4`
- **Signature**: `def reboot_instance2(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootInstance2ErrorBody]`
- **Error**: `RebootInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootInstanceOrStr` | `amazon_lightsail/models/enums/x_amz_target_reboot_instance.py` |
| `RebootInstance2ErrorBody` | `amazon_lightsail/errors/reboot_instance2_error.py` |

### client.operations.reboot_relational_database

- **Route**: `POST /#RebootRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def reboot_relational_database(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootRelationalDatabaseErrorBody]`
- **Error**: `RebootRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_reboot_relational_database.py` |
| `RebootRelationalDatabaseErrorBody` | `amazon_lightsail/errors/reboot_relational_database_error.py` |

### client.operations.release_static_ip

- **Route**: `POST /#ReleaseStaticIp`
- **Auth**: `sigv4`
- **Signature**: `def release_static_ip(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReleaseStaticIpErrorBody]`
- **Error**: `ReleaseStaticIpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReleaseStaticIpOrStr` | `amazon_lightsail/models/enums/x_amz_target_release_static_ip.py` |
| `ReleaseStaticIpErrorBody` | `amazon_lightsail/errors/release_static_ip_error.py` |

### client.operations.unpeer_vpc2

- **Route**: `POST /#UnpeerVpc`
- **Auth**: `sigv4`
- **Signature**: `def unpeer_vpc2(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnpeerVpc2ErrorBody]`
- **Error**: `UnpeerVpc2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnpeerVpcOrStr` | `amazon_lightsail/models/enums/x_amz_target_unpeer_vpc.py` |
| `UnpeerVpc2ErrorBody` | `amazon_lightsail/errors/unpeer_vpc2_error.py` |

