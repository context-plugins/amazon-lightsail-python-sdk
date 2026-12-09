<!-- Generated file — do not edit; regenerated with the SDK. -->

# Alarms — operations

Accessor: `client.alarms` · Source: `amazon_lightsail/apis/alarms.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.alarms.delete_alarm

- **Route**: `POST /#DeleteAlarm`
- **Auth**: `sigv4`
- **Signature**: `def delete_alarm(x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAlarmErrorBody]`
- **Error**: `DeleteAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailAlarmsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_alarms_api.py` |
| `DeleteAlarmErrorBody` | `amazon_lightsail/errors/delete_alarm_error.py` |

### client.alarms.get_alarms

- **Route**: `POST /#GetAlarms`
- **Auth**: `sigv4`
- **Signature**: `def get_alarms(x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAlarmsErrorBody]`
- **Error**: `GetAlarmsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAlarmsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_alarms.py` |
| `GetAlarmsErrorBody` | `amazon_lightsail/errors/get_alarms_error.py` |

### client.alarms.put_alarm

- **Route**: `POST /#PutAlarm`
- **Auth**: `sigv4`
- **Signature**: `def put_alarm(x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAlarmErrorBody]`
- **Error**: `PutAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAlarmOrStr` | `amazon_lightsail/models/enums/x_amz_target_put_alarm.py` |
| `PutAlarmErrorBody` | `amazon_lightsail/errors/put_alarm_error.py` |

### client.alarms.test_alarm

- **Route**: `POST /#TestAlarm`
- **Auth**: `sigv4`
- **Signature**: `def test_alarm(x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestAlarmErrorBody]`
- **Error**: `TestAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestAlarmOrStr` | `amazon_lightsail/models/enums/x_amz_target_test_alarm.py` |
| `TestAlarmErrorBody` | `amazon_lightsail/errors/test_alarm_error.py` |

