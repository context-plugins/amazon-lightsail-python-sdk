<!-- Generated file — do not edit; regenerated with the SDK. -->

# Snapshots — operations

Accessor: `client.snapshots` · Source: `amazon_lightsail/apis/snapshots.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.snapshots.copy_snapshot2

- **Route**: `POST /#CopySnapshot`
- **Auth**: `sigv4`
- **Signature**: `def copy_snapshot2(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopySnapshot2ErrorBody]`
- **Error**: `CopySnapshot2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCopySnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_copy_snapshot.py` |
| `CopySnapshot2ErrorBody` | `amazon_lightsail/errors/copy_snapshot2_error.py` |

### client.snapshots.create_disk_from_snapshot

- **Route**: `POST /#CreateDiskFromSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_disk_from_snapshot(x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDiskFromSnapshotErrorBody]`
- **Error**: `CreateDiskFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDiskFromSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_disk_from_snapshot.py` |
| `CreateDiskFromSnapshotErrorBody` | `amazon_lightsail/errors/create_disk_from_snapshot_error.py` |

### client.snapshots.create_disk_snapshot

- **Route**: `POST /#CreateDiskSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_disk_snapshot(x_amz_target: XAmzTargetCreateDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDiskSnapshotErrorBody]`
- **Error**: `CreateDiskSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDiskSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_disk_snapshot.py` |
| `CreateDiskSnapshotErrorBody` | `amazon_lightsail/errors/create_disk_snapshot_error.py` |

### client.snapshots.create_instance_snapshot

- **Route**: `POST /#CreateInstanceSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_instance_snapshot(x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceSnapshotErrorBody]`
- **Error**: `CreateInstanceSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstanceSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_instance_snapshot.py` |
| `CreateInstanceSnapshotErrorBody` | `amazon_lightsail/errors/create_instance_snapshot_error.py` |

### client.snapshots.create_instances_from_snapshot2

- **Route**: `POST /#CreateInstancesFromSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_instances_from_snapshot2(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstancesFromSnapshot2ErrorBody]`
- **Error**: `CreateInstancesFromSnapshot2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstancesFromSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_instances_from_snapshot.py` |
| `CreateInstancesFromSnapshot2ErrorBody` | `amazon_lightsail/errors/create_instances_from_snapshot2_error.py` |

### client.snapshots.delete_auto_snapshot

- **Route**: `POST /#DeleteAutoSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_auto_snapshot(x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAutoSnapshotErrorBody]`
- **Error**: `DeleteAutoSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAutoSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_auto_snapshot.py` |
| `DeleteAutoSnapshotErrorBody` | `amazon_lightsail/errors/delete_auto_snapshot_error.py` |

### client.snapshots.delete_disk_snapshot

- **Route**: `POST /#DeleteDiskSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_disk_snapshot(x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDiskSnapshotErrorBody]`
- **Error**: `DeleteDiskSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDiskSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_disk_snapshot.py` |
| `DeleteDiskSnapshotErrorBody` | `amazon_lightsail/errors/delete_disk_snapshot_error.py` |

### client.snapshots.delete_instance_snapshot

- **Route**: `POST /#DeleteInstanceSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_instance_snapshot(x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceSnapshotErrorBody]`
- **Error**: `DeleteInstanceSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_instance_snapshot.py` |
| `DeleteInstanceSnapshotErrorBody` | `amazon_lightsail/errors/delete_instance_snapshot_error.py` |

### client.snapshots.export_snapshot

- **Route**: `POST /#ExportSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def export_snapshot(x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportSnapshotErrorBody]`
- **Error**: `ExportSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailSnapshotsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_snapshots_api.py` |
| `ExportSnapshotErrorBody` | `amazon_lightsail/errors/export_snapshot_error.py` |

### client.snapshots.get_auto_snapshots

- **Route**: `POST /#GetAutoSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def get_auto_snapshots(x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAutoSnapshotsErrorBody]`
- **Error**: `GetAutoSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAutoSnapshotsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_auto_snapshots.py` |
| `GetAutoSnapshotsErrorBody` | `amazon_lightsail/errors/get_auto_snapshots_error.py` |

### client.snapshots.get_disk_snapshot

- **Route**: `POST /#GetDiskSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def get_disk_snapshot(x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDiskSnapshotErrorBody]`
- **Error**: `GetDiskSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDiskSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_disk_snapshot.py` |
| `GetDiskSnapshotErrorBody` | `amazon_lightsail/errors/get_disk_snapshot_error.py` |

### client.snapshots.get_disk_snapshots

- **Route**: `POST /#GetDiskSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def get_disk_snapshots(x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDiskSnapshotsErrorBody]`
- **Error**: `GetDiskSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDiskSnapshotsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_disk_snapshots.py` |
| `GetDiskSnapshotsErrorBody` | `amazon_lightsail/errors/get_disk_snapshots_error.py` |

### client.snapshots.get_export_snapshot_records

- **Route**: `POST /#GetExportSnapshotRecords`
- **Auth**: `sigv4`
- **Signature**: `def get_export_snapshot_records(x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetExportSnapshotRecordsErrorBody]`
- **Error**: `GetExportSnapshotRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetExportSnapshotRecordsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_export_snapshot_records.py` |
| `GetExportSnapshotRecordsErrorBody` | `amazon_lightsail/errors/get_export_snapshot_records_error.py` |

### client.snapshots.get_instance_snapshot

- **Route**: `POST /#GetInstanceSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_snapshot(x_amz_target: XAmzTargetGetInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceSnapshotErrorBody]`
- **Error**: `GetInstanceSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_snapshot.py` |
| `GetInstanceSnapshotErrorBody` | `amazon_lightsail/errors/get_instance_snapshot_error.py` |

### client.snapshots.get_instance_snapshots

- **Route**: `POST /#GetInstanceSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_snapshots(x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceSnapshotsErrorBody]`
- **Error**: `GetInstanceSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceSnapshotsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_instance_snapshots.py` |
| `GetInstanceSnapshotsErrorBody` | `amazon_lightsail/errors/get_instance_snapshots_error.py` |

