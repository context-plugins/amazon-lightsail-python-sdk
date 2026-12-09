<!-- Generated file — do not edit; regenerated with the SDK. -->

# Blockstorage — operations

Accessor: `client.blockstorage` · Source: `amazon_lightsail/apis/blockstorage.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.blockstorage.attach_disk

- **Route**: `POST /#AttachDisk`
- **Auth**: `sigv4`
- **Signature**: `def attach_disk(x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachDiskErrorBody]`
- **Error**: `AttachDiskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailBlockstorageApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_blockstorage_api.py` |
| `AttachDiskErrorBody` | `amazon_lightsail/errors/attach_disk_error.py` |

### client.blockstorage.create_disk

- **Route**: `POST /#CreateDisk`
- **Auth**: `sigv4`
- **Signature**: `def create_disk(x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDiskErrorBody]`
- **Error**: `CreateDiskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDiskOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_disk.py` |
| `CreateDiskErrorBody` | `amazon_lightsail/errors/create_disk_error.py` |

### client.blockstorage.delete_disk

- **Route**: `POST /#DeleteDisk`
- **Auth**: `sigv4`
- **Signature**: `def delete_disk(x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDiskErrorBody]`
- **Error**: `DeleteDiskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDiskOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_disk.py` |
| `DeleteDiskErrorBody` | `amazon_lightsail/errors/delete_disk_error.py` |

### client.blockstorage.detach_disk

- **Route**: `POST /#DetachDisk`
- **Auth**: `sigv4`
- **Signature**: `def detach_disk(x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachDiskErrorBody]`
- **Error**: `DetachDiskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachDiskOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_disk.py` |
| `DetachDiskErrorBody` | `amazon_lightsail/errors/detach_disk_error.py` |

### client.blockstorage.get_disk

- **Route**: `POST /#GetDisk`
- **Auth**: `sigv4`
- **Signature**: `def get_disk(x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDiskErrorBody]`
- **Error**: `GetDiskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDiskOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_disk.py` |
| `GetDiskErrorBody` | `amazon_lightsail/errors/get_disk_error.py` |

### client.blockstorage.get_disks

- **Route**: `POST /#GetDisks`
- **Auth**: `sigv4`
- **Signature**: `def get_disks(x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDisksErrorBody]`
- **Error**: `GetDisksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDisksOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_disks.py` |
| `GetDisksErrorBody` | `amazon_lightsail/errors/get_disks_error.py` |

