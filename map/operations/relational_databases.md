<!-- Generated file — do not edit; regenerated with the SDK. -->

# RelationalDatabases — operations

Accessor: `client.relational_databases` · Source: `amazon_lightsail/apis/relational_databases.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.relational_databases.create_relational_database

- **Route**: `POST /#CreateRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def create_relational_database(x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRelationalDatabaseErrorBody]`
- **Error**: `CreateRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_relational_databases_api.py` |
| `CreateRelationalDatabaseErrorBody` | `amazon_lightsail/errors/create_relational_database_error.py` |

### client.relational_databases.create_relational_database_from_snapshot

- **Route**: `POST /#CreateRelationalDatabaseFromSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_relational_database_from_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRelationalDatabaseFromSnapshotErrorBody]`
- **Error**: `CreateRelationalDatabaseFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_relational_database_from_snapshot.py` |
| `CreateRelationalDatabaseFromSnapshotErrorBody` | `amazon_lightsail/errors/create_relational_database_from_snapshot_error.py` |

### client.relational_databases.create_relational_database_snapshot

- **Route**: `POST /#CreateRelationalDatabaseSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_relational_database_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRelationalDatabaseSnapshotErrorBody]`
- **Error**: `CreateRelationalDatabaseSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRelationalDatabaseSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_relational_database_snapshot.py` |
| `CreateRelationalDatabaseSnapshotErrorBody` | `amazon_lightsail/errors/create_relational_database_snapshot_error.py` |

### client.relational_databases.delete_relational_database

- **Route**: `POST /#DeleteRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def delete_relational_database(x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRelationalDatabaseErrorBody]`
- **Error**: `DeleteRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_relational_database.py` |
| `DeleteRelationalDatabaseErrorBody` | `amazon_lightsail/errors/delete_relational_database_error.py` |

### client.relational_databases.delete_relational_database_snapshot

- **Route**: `POST /#DeleteRelationalDatabaseSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_relational_database_snapshot(x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRelationalDatabaseSnapshotErrorBody]`
- **Error**: `DeleteRelationalDatabaseSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRelationalDatabaseSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_relational_database_snapshot.py` |
| `DeleteRelationalDatabaseSnapshotErrorBody` | `amazon_lightsail/errors/delete_relational_database_snapshot_error.py` |

### client.relational_databases.get_relational_database

- **Route**: `POST /#GetRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database(x_amz_target: XAmzTargetGetRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseErrorBody]`
- **Error**: `GetRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database.py` |
| `GetRelationalDatabaseErrorBody` | `amazon_lightsail/errors/get_relational_database_error.py` |

### client.relational_databases.get_relational_database_blueprints

- **Route**: `POST /#GetRelationalDatabaseBlueprints`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_blueprints(x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseBlueprintsErrorBody]`
- **Error**: `GetRelationalDatabaseBlueprintsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseBlueprintsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_blueprints.py` |
| `GetRelationalDatabaseBlueprintsErrorBody` | `amazon_lightsail/errors/get_relational_database_blueprints_error.py` |

### client.relational_databases.get_relational_database_bundles

- **Route**: `POST /#GetRelationalDatabaseBundles`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_bundles(x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseBundlesErrorBody]`
- **Error**: `GetRelationalDatabaseBundlesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseBundlesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_bundles.py` |
| `GetRelationalDatabaseBundlesErrorBody` | `amazon_lightsail/errors/get_relational_database_bundles_error.py` |

### client.relational_databases.get_relational_database_events

- **Route**: `POST /#GetRelationalDatabaseEvents`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_events(x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseEventsErrorBody]`
- **Error**: `GetRelationalDatabaseEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseEventsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_events.py` |
| `GetRelationalDatabaseEventsErrorBody` | `amazon_lightsail/errors/get_relational_database_events_error.py` |

### client.relational_databases.get_relational_database_log_events

- **Route**: `POST /#GetRelationalDatabaseLogEvents`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_log_events(x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseLogEventsErrorBody]`
- **Error**: `GetRelationalDatabaseLogEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseLogEventsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_log_events.py` |
| `GetRelationalDatabaseLogEventsErrorBody` | `amazon_lightsail/errors/get_relational_database_log_events_error.py` |

### client.relational_databases.get_relational_database_log_streams

- **Route**: `POST /#GetRelationalDatabaseLogStreams`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_log_streams(x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseLogStreamsErrorBody]`
- **Error**: `GetRelationalDatabaseLogStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseLogStreamsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_log_streams.py` |
| `GetRelationalDatabaseLogStreamsErrorBody` | `amazon_lightsail/errors/get_relational_database_log_streams_error.py` |

### client.relational_databases.get_relational_database_master_user_password

- **Route**: `POST /#GetRelationalDatabaseMasterUserPassword`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_master_user_password(x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseMasterUserPasswordErrorBody]`
- **Error**: `GetRelationalDatabaseMasterUserPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_master_user_password.py` |
| `GetRelationalDatabaseMasterUserPasswordErrorBody` | `amazon_lightsail/errors/get_relational_database_master_user_password_error.py` |

### client.relational_databases.get_relational_database_metric_data

- **Route**: `POST /#GetRelationalDatabaseMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_metric_data(x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseMetricDataErrorBody]`
- **Error**: `GetRelationalDatabaseMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_metric_data.py` |
| `GetRelationalDatabaseMetricDataErrorBody` | `amazon_lightsail/errors/get_relational_database_metric_data_error.py` |

### client.relational_databases.get_relational_database_parameters

- **Route**: `POST /#GetRelationalDatabaseParameters`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_parameters(x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseParametersErrorBody]`
- **Error**: `GetRelationalDatabaseParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseParametersOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_parameters.py` |
| `GetRelationalDatabaseParametersErrorBody` | `amazon_lightsail/errors/get_relational_database_parameters_error.py` |

### client.relational_databases.get_relational_database_snapshot

- **Route**: `POST /#GetRelationalDatabaseSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_snapshot(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseSnapshotErrorBody]`
- **Error**: `GetRelationalDatabaseSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseSnapshotOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_snapshot.py` |
| `GetRelationalDatabaseSnapshotErrorBody` | `amazon_lightsail/errors/get_relational_database_snapshot_error.py` |

### client.relational_databases.get_relational_database_snapshots

- **Route**: `POST /#GetRelationalDatabaseSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_database_snapshots(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabaseSnapshotsErrorBody]`
- **Error**: `GetRelationalDatabaseSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabaseSnapshotsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_database_snapshots.py` |
| `GetRelationalDatabaseSnapshotsErrorBody` | `amazon_lightsail/errors/get_relational_database_snapshots_error.py` |

### client.relational_databases.get_relational_databases

- **Route**: `POST /#GetRelationalDatabases`
- **Auth**: `sigv4`
- **Signature**: `def get_relational_databases(x_amz_target: XAmzTargetGetRelationalDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRelationalDatabasesErrorBody]`
- **Error**: `GetRelationalDatabasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRelationalDatabasesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_relational_databases.py` |
| `GetRelationalDatabasesErrorBody` | `amazon_lightsail/errors/get_relational_databases_error.py` |

### client.relational_databases.reboot_relational_database2

- **Route**: `POST /#RebootRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def reboot_relational_database2(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootRelationalDatabase2ErrorBody]`
- **Error**: `RebootRelationalDatabase2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_reboot_relational_database.py` |
| `RebootRelationalDatabase2ErrorBody` | `amazon_lightsail/errors/reboot_relational_database2_error.py` |

### client.relational_databases.start_relational_database

- **Route**: `POST /#StartRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def start_relational_database(x_amz_target: XAmzTargetStartRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartRelationalDatabaseErrorBody]`
- **Error**: `StartRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_start_relational_database.py` |
| `StartRelationalDatabaseErrorBody` | `amazon_lightsail/errors/start_relational_database_error.py` |

### client.relational_databases.stop_relational_database

- **Route**: `POST /#StopRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def stop_relational_database(x_amz_target: XAmzTargetStopRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopRelationalDatabaseErrorBody]`
- **Error**: `StopRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_stop_relational_database.py` |
| `StopRelationalDatabaseErrorBody` | `amazon_lightsail/errors/stop_relational_database_error.py` |

### client.relational_databases.update_relational_database

- **Route**: `POST /#UpdateRelationalDatabase`
- **Auth**: `sigv4`
- **Signature**: `def update_relational_database(x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRelationalDatabaseErrorBody]`
- **Error**: `UpdateRelationalDatabaseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRelationalDatabaseOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_relational_database.py` |
| `UpdateRelationalDatabaseErrorBody` | `amazon_lightsail/errors/update_relational_database_error.py` |

### client.relational_databases.update_relational_database_parameters

- **Route**: `POST /#UpdateRelationalDatabaseParameters`
- **Auth**: `sigv4`
- **Signature**: `def update_relational_database_parameters(x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRelationalDatabaseParametersErrorBody]`
- **Error**: `UpdateRelationalDatabaseParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRelationalDatabaseParametersOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_relational_database_parameters.py` |
| `UpdateRelationalDatabaseParametersErrorBody` | `amazon_lightsail/errors/update_relational_database_parameters_error.py` |

