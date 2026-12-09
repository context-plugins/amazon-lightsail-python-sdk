# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonLightsailClient](amazon_lightsail/client.py)

## Account

> Source: [Account](amazon_lightsail/apis/account.py)

<details>
<summary><code>def create_cloud_formation_stack(x_amz_target: XAmzTargetCreateCloudFormationStackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCloudFormationStackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS CloudFormation stack created. Use the get cloud formation stack records operation to get a list of the CloudFormation stacks created. Wait until after your new Amazon EC2 instance is created before running the create cloud formation stack operation again with the same export snapshot record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.create_cloud_formation_stack(
    XAmzTargetCreateCloudFormationStack.LIGHTSAIL_20161128_CREATE_CLOUD_FORMATION_STACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCloudFormationStackErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.create_cloud_formation_stack(
    XAmzTargetCreateCloudFormationStack.LIGHTSAIL_20161128_CREATE_CLOUD_FORMATION_STACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCloudFormationStackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCloudFormationStackOrStr](amazon_lightsail/models/enums/x_amz_target_create_cloud_formation_stack.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateCloudFormationStackErrorBody](amazon_lightsail/errors/create_cloud_formation_stack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCloudFormationStackErrorBody](amazon_lightsail/errors/create_cloud_formation_stack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_gui_session_access_details(x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGuiSessionAccessDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL initiates a web-based Amazon DCV session to the virtual computer's operating session. Use StartGUISession to open the session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.create_gui_session_access_details(
    XAmzTargetCreateGuiSessionAccessDetails.LIGHTSAIL_20161128_CREATE_GUI_SESSION_ACCESS_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGuiSessionAccessDetailsErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.create_gui_session_access_details(
    XAmzTargetCreateGuiSessionAccessDetails.LIGHTSAIL_20161128_CREATE_GUI_SESSION_ACCESS_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGuiSessionAccessDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGuiSessionAccessDetailsOrStr](amazon_lightsail/models/enums/x_amz_target_create_gui_session_access_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateGuiSessionAccessDetailsErrorBody](amazon_lightsail/errors/create_gui_session_access_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGuiSessionAccessDetailsErrorBody](amazon_lightsail/errors/create_gui_session_access_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_known_host_keys(x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteKnownHostKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to the instance after a host key mismatch. Perform this operation only if you were expecting the host key or certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more information, see Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.delete_known_host_keys(
    XAmzTargetDeleteKnownHostKeys.LIGHTSAIL_20161128_DELETE_KNOWN_HOST_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKnownHostKeysErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.delete_known_host_keys(
    XAmzTargetDeleteKnownHostKeys.LIGHTSAIL_20161128_DELETE_KNOWN_HOST_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKnownHostKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteKnownHostKeysOrStr](amazon_lightsail/models/enums/x_amz_target_delete_known_host_keys.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteKnownHostKeysErrorBody](amazon_lightsail/errors/delete_known_host_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteKnownHostKeysErrorBody](amazon_lightsail/errors/delete_known_host_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_add_on(x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableAddOnErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.disable_add_on(XAmzTargetDisableAddOn.LIGHTSAIL_20161128_DISABLE_ADD_ON)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableAddOnErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.disable_add_on(
    XAmzTargetDisableAddOn.LIGHTSAIL_20161128_DISABLE_ADD_ON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableAddOnErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableAddOnOrStr](amazon_lightsail/models/enums/x_amz_target_disable_add_on.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DisableAddOnErrorBody](amazon_lightsail/errors/disable_add_on_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableAddOnErrorBody](amazon_lightsail/errors/disable_add_on_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_add_on(x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableAddOnErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.enable_add_on(XAmzTargetEnableAddOn.LIGHTSAIL_20161128_ENABLE_ADD_ON)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableAddOnErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.enable_add_on(
    XAmzTargetEnableAddOn.LIGHTSAIL_20161128_ENABLE_ADD_ON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableAddOnErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableAddOnOrStr](amazon_lightsail/models/enums/x_amz_target_enable_add_on.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [EnableAddOnErrorBody](amazon_lightsail/errors/enable_add_on_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableAddOnErrorBody](amazon_lightsail/errors/enable_add_on_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_active_names(x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetActiveNamesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the names of all active (not deleted) resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_active_names(XAmzTargetGetActiveNames.LIGHTSAIL_20161128_GET_ACTIVE_NAMES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActiveNamesErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.get_active_names(
    XAmzTargetGetActiveNames.LIGHTSAIL_20161128_GET_ACTIVE_NAMES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActiveNamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetActiveNamesOrStr](amazon_lightsail/models/enums/x_amz_target_get_active_names.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetActiveNamesErrorBody](amazon_lightsail/errors/get_active_names_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetActiveNamesErrorBody](amazon_lightsail/errors/get_active_names_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cloud_formation_stack_records(x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCloudFormationStackRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the CloudFormation stack record created as a result of the create cloud formation stack operation. An AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_cloud_formation_stack_records(
    XAmzTargetGetCloudFormationStackRecords.LIGHTSAIL_20161128_GET_CLOUD_FORMATION_STACK_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCloudFormationStackRecordsErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.get_cloud_formation_stack_records(
    XAmzTargetGetCloudFormationStackRecords.LIGHTSAIL_20161128_GET_CLOUD_FORMATION_STACK_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCloudFormationStackRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCloudFormationStackRecordsOrStr](amazon_lightsail/models/enums/x_amz_target_get_cloud_formation_stack_records.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetCloudFormationStackRecordsErrorBody](amazon_lightsail/errors/get_cloud_formation_stack_records_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCloudFormationStackRecordsErrorBody](amazon_lightsail/errors/get_cloud_formation_stack_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the profile of the Amazon Lightsail account that makes the request. The response includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_profile(XAmzTargetGetProfile.LIGHTSAIL_20161128_GET_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.get_profile(XAmzTargetGetProfile.LIGHTSAIL_20161128_GET_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProfileOrStr](amazon_lightsail/models/enums/x_amz_target_get_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetProfileErrorBody](amazon_lightsail/errors/get_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProfileErrorBody](amazon_lightsail/errors/get_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def is_vpc_peered(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IsVpcPeeredErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a Boolean value indicating whether your Lightsail VPC is peered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.is_vpc_peered(XAmzTarget.LIGHTSAIL_20161128_IS_VPC_PEERED)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IsVpcPeeredErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.is_vpc_peered(XAmzTarget.LIGHTSAIL_20161128_IS_VPC_PEERED)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IsVpcPeeredErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_lightsail/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [IsVpcPeeredErrorBody](amazon_lightsail/errors/is_vpc_peered_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IsVpcPeeredErrorBody](amazon_lightsail/errors/is_vpc_peered_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def peer_vpc(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PeerVpcErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Peers the Lightsail VPC with the user's default VPC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.peer_vpc(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PeerVpcErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.peer_vpc(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PeerVpcErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPeerVpcOrStr](amazon_lightsail/models/enums/x_amz_target_peer_vpc.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [PeerVpcErrorBody](amazon_lightsail/errors/peer_vpc_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PeerVpcErrorBody](amazon_lightsail/errors/peer_vpc_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_ip_address_type(x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetIpAddressTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the IP address type for an Amazon Lightsail resource. Use this action to enable dual-stack for a resource, which enables IPv4 and IPv6 for the specified resource. Alternately, you can use this action to disable dual-stack, and enable IPv4 only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.set_ip_address_type(
    XAmzTargetSetIpAddressType.LIGHTSAIL_20161128_SET_IP_ADDRESS_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIpAddressTypeErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.set_ip_address_type(
    XAmzTargetSetIpAddressType.LIGHTSAIL_20161128_SET_IP_ADDRESS_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIpAddressTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetIpAddressTypeOrStr](amazon_lightsail/models/enums/x_amz_target_set_ip_address_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [SetIpAddressTypeErrorBody](amazon_lightsail/errors/set_ip_address_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetIpAddressTypeErrorBody](amazon_lightsail/errors/set_ip_address_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_gui_session(x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartGuiSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a graphical user interface (GUI) session that’s used to access a virtual computer’s operating system and application. The session will be active for 1 hour. Use this action to resume the session after it expires.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.start_gui_session(
    XAmzTargetStartGuiSession.LIGHTSAIL_20161128_START_GUI_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGuiSessionErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.start_gui_session(
    XAmzTargetStartGuiSession.LIGHTSAIL_20161128_START_GUI_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGuiSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartGuiSessionOrStr](amazon_lightsail/models/enums/x_amz_target_start_gui_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StartGuiSessionErrorBody](amazon_lightsail/errors/start_gui_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartGuiSessionErrorBody](amazon_lightsail/errors/start_gui_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_gui_session(x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopGuiSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Terminates a web-based Amazon DCV session that’s used to access a virtual computer’s operating system or application. The session will close and any unsaved data will be lost.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.stop_gui_session(XAmzTargetStopGuiSession.LIGHTSAIL_20161128_STOP_GUI_SESSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGuiSessionErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.stop_gui_session(
    XAmzTargetStopGuiSession.LIGHTSAIL_20161128_STOP_GUI_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGuiSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopGuiSessionOrStr](amazon_lightsail/models/enums/x_amz_target_stop_gui_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StopGuiSessionErrorBody](amazon_lightsail/errors/stop_gui_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopGuiSessionErrorBody](amazon_lightsail/errors/stop_gui_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unpeer_vpc(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnpeerVpcErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unpeers the Lightsail VPC from the user's default VPC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.unpeer_vpc(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpeerVpcErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.unpeer_vpc(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpeerVpcErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnpeerVpcOrStr](amazon_lightsail/models/enums/x_amz_target_unpeer_vpc.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UnpeerVpcErrorBody](amazon_lightsail/errors/unpeer_vpc_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnpeerVpcErrorBody](amazon_lightsail/errors/unpeer_vpc_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Alarms

> Source: [Alarms](amazon_lightsail/apis/alarms.py)

<details>
<summary><code>def delete_alarm(x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an alarm. An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.delete_alarm(
    XAmzTargetAmazonLightsailAlarmsApi.LIGHTSAIL_20161128_DELETE_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAlarmErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.delete_alarm(
    XAmzTargetAmazonLightsailAlarmsApi.LIGHTSAIL_20161128_DELETE_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailAlarmsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_alarms_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteAlarmErrorBody](amazon_lightsail/errors/delete_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAlarmErrorBody](amazon_lightsail/errors/delete_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_alarms(x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAlarmsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the configured alarms. Specify an alarm name in your request to return information about a specific alarm, or specify a monitored resource name to return information about all alarms for a specific resource. An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.get_alarms(XAmzTargetGetAlarms.LIGHTSAIL_20161128_GET_ALARMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAlarmsErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.get_alarms(XAmzTargetGetAlarms.LIGHTSAIL_20161128_GET_ALARMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAlarmsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAlarmsOrStr](amazon_lightsail/models/enums/x_amz_target_get_alarms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetAlarmsErrorBody](amazon_lightsail/errors/get_alarms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAlarmsErrorBody](amazon_lightsail/errors/get_alarms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_alarm(x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an alarm, and associates it with the specified metric. An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail. When this action creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. The alarm is then evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous configuration of the alarm. The alarm is then evaluated with the updated configuration. The put alarm operation supports tag-based access control via request tags. For more information, see the Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.put_alarm(XAmzTargetPutAlarm.LIGHTSAIL_20161128_PUT_ALARM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAlarmErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.put_alarm(XAmzTargetPutAlarm.LIGHTSAIL_20161128_PUT_ALARM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAlarmOrStr](amazon_lightsail/models/enums/x_amz_target_put_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [PutAlarmErrorBody](amazon_lightsail/errors/put_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAlarmErrorBody](amazon_lightsail/errors/put_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_alarm(x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests an alarm by displaying a banner on the Amazon Lightsail console. If a notification trigger is configured for the specified alarm, the test also sends a notification to the notification protocol (Email and/or SMS) configured for the alarm. An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.test_alarm(XAmzTargetTestAlarm.LIGHTSAIL_20161128_TEST_ALARM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestAlarmErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.test_alarm(XAmzTargetTestAlarm.LIGHTSAIL_20161128_TEST_ALARM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestAlarmOrStr](amazon_lightsail/models/enums/x_amz_target_test_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [TestAlarmErrorBody](amazon_lightsail/errors/test_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestAlarmErrorBody](amazon_lightsail/errors/test_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Blockstorage

> Source: [Blockstorage](amazon_lightsail/apis/blockstorage.py)

<details>
<summary><code>def attach_disk(x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachDiskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with the specified disk name. The attach disk operation supports tag-based access control via resource tags applied to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.attach_disk(
    XAmzTargetAmazonLightsailBlockstorageApi.LIGHTSAIL_20161128_ATTACH_DISK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachDiskErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.attach_disk(
    XAmzTargetAmazonLightsailBlockstorageApi.LIGHTSAIL_20161128_ATTACH_DISK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachDiskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailBlockstorageApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_blockstorage_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachDiskErrorBody](amazon_lightsail/errors/attach_disk_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachDiskErrorBody](amazon_lightsail/errors/attach_disk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_disk(x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDiskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.create_disk(XAmzTargetCreateDisk.LIGHTSAIL_20161128_CREATE_DISK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.create_disk(
    XAmzTargetCreateDisk.LIGHTSAIL_20161128_CREATE_DISK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDiskOrStr](amazon_lightsail/models/enums/x_amz_target_create_disk.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDiskErrorBody](amazon_lightsail/errors/create_disk_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDiskErrorBody](amazon_lightsail/errors/create_disk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_disk(x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDiskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified block storage disk. The disk must be in the available state (not attached to a Lightsail instance). The disk may remain in the deleting state for several minutes. The delete disk operation supports tag-based access control via resource tags applied to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.delete_disk(XAmzTargetDeleteDisk.LIGHTSAIL_20161128_DELETE_DISK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiskErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.delete_disk(
    XAmzTargetDeleteDisk.LIGHTSAIL_20161128_DELETE_DISK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDiskOrStr](amazon_lightsail/models/enums/x_amz_target_delete_disk.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteDiskErrorBody](amazon_lightsail/errors/delete_disk_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDiskErrorBody](amazon_lightsail/errors/delete_disk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_disk(x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachDiskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the device within your operating system before stopping the instance and detaching the disk. The detach disk operation supports tag-based access control via resource tags applied to the resource identified by disk name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.detach_disk(XAmzTargetDetachDisk.LIGHTSAIL_20161128_DETACH_DISK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachDiskErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.detach_disk(
    XAmzTargetDetachDisk.LIGHTSAIL_20161128_DETACH_DISK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachDiskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachDiskOrStr](amazon_lightsail/models/enums/x_amz_target_detach_disk.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachDiskErrorBody](amazon_lightsail/errors/detach_disk_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachDiskErrorBody](amazon_lightsail/errors/detach_disk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_disk(x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDiskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific block storage disk.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.get_disk(XAmzTargetGetDisk.LIGHTSAIL_20161128_GET_DISK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.get_disk(XAmzTargetGetDisk.LIGHTSAIL_20161128_GET_DISK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDiskOrStr](amazon_lightsail/models/enums/x_amz_target_get_disk.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDiskErrorBody](amazon_lightsail/errors/get_disk_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDiskErrorBody](amazon_lightsail/errors/get_disk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_disks(x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDisksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all block storage disks in your AWS account and region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blockstorage.with_raw_response.get_disks(XAmzTargetGetDisks.LIGHTSAIL_20161128_GET_DISKS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDisksErrorBody
```

**Async**

```python
result = await async_client.blockstorage.with_raw_response.get_disks(XAmzTargetGetDisks.LIGHTSAIL_20161128_GET_DISKS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDisksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDisksOrStr](amazon_lightsail/models/enums/x_amz_target_get_disks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDisksErrorBody](amazon_lightsail/errors/get_disks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDisksErrorBody](amazon_lightsail/errors/get_disks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Blueprints

> Source: [Blueprints](amazon_lightsail/apis/blueprints.py)

<details>
<summary><code>def get_blueprints(x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBlueprintsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of available instance images, or blueprints. You can use a blueprint to create a new instance already running a specific operating system, as well as a preinstalled app or development stack. The software each instance is running depends on the blueprint image you choose. Use active blueprints when creating new instances. Inactive blueprints are listed to support customers with existing instances and are not necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to operating system updates or new application releases.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.blueprints.with_raw_response.get_blueprints(
    XAmzTargetAmazonLightsailBlueprintsApi.LIGHTSAIL_20161128_GET_BLUEPRINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBlueprintsErrorBody
```

**Async**

```python
result = await async_client.blueprints.with_raw_response.get_blueprints(
    XAmzTargetAmazonLightsailBlueprintsApi.LIGHTSAIL_20161128_GET_BLUEPRINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBlueprintsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailBlueprintsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_blueprints_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBlueprintsErrorBody](amazon_lightsail/errors/get_blueprints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBlueprintsErrorBody](amazon_lightsail/errors/get_blueprints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Buckets

> Source: [Buckets](amazon_lightsail/apis/buckets.py)

<details>
<summary><code>def create_bucket(x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBucketErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Lightsail bucket. A bucket is a cloud storage resource available in the Lightsail object storage service. Use buckets to store objects such as data and its descriptive metadata. For more information about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.create_bucket(
    XAmzTargetAmazonLightsailBucketsApi.LIGHTSAIL_20161128_CREATE_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBucketErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.create_bucket(
    XAmzTargetAmazonLightsailBucketsApi.LIGHTSAIL_20161128_CREATE_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBucketErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailBucketsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_buckets_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateBucketErrorBody](amazon_lightsail/errors/create_bucket_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBucketErrorBody](amazon_lightsail/errors/create_bucket_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_bucket_access_key(x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBucketAccessKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID and corresponding secret access key. Access keys grant full programmatic access to the specified bucket and its objects. You can have a maximum of two access keys per bucket. Use the GetBucketAccessKeys action to get a list of current access keys for a specific bucket. For more information about access keys, see Creating access keys for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide. The secretAccessKey value is returned only in response to the CreateBucketAccessKey action. You can get a secret access key only when you first create an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a new access key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.create_bucket_access_key(
    XAmzTargetCreateBucketAccessKey.LIGHTSAIL_20161128_CREATE_BUCKET_ACCESS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBucketAccessKeyErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.create_bucket_access_key(
    XAmzTargetCreateBucketAccessKey.LIGHTSAIL_20161128_CREATE_BUCKET_ACCESS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBucketAccessKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateBucketAccessKeyOrStr](amazon_lightsail/models/enums/x_amz_target_create_bucket_access_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateBucketAccessKeyErrorBody](amazon_lightsail/errors/create_bucket_access_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBucketAccessKeyErrorBody](amazon_lightsail/errors/create_bucket_access_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_bucket(x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBucketErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Amazon Lightsail bucket. When you delete your bucket, the bucket name is released and can be reused for a new bucket in your account or another Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.delete_bucket(XAmzTargetDeleteBucket.LIGHTSAIL_20161128_DELETE_BUCKET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBucketErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.delete_bucket(
    XAmzTargetDeleteBucket.LIGHTSAIL_20161128_DELETE_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBucketErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBucketOrStr](amazon_lightsail/models/enums/x_amz_target_delete_bucket.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteBucketErrorBody](amazon_lightsail/errors/delete_bucket_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBucketErrorBody](amazon_lightsail/errors/delete_bucket_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_bucket_access_key(x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBucketAccessKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an access key for the specified Amazon Lightsail bucket. We recommend that you delete an access key if the secret access key is compromised. For more information about access keys, see Creating access keys for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.delete_bucket_access_key(
    XAmzTargetDeleteBucketAccessKey.LIGHTSAIL_20161128_DELETE_BUCKET_ACCESS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBucketAccessKeyErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.delete_bucket_access_key(
    XAmzTargetDeleteBucketAccessKey.LIGHTSAIL_20161128_DELETE_BUCKET_ACCESS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBucketAccessKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBucketAccessKeyOrStr](amazon_lightsail/models/enums/x_amz_target_delete_bucket_access_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteBucketAccessKeyErrorBody](amazon_lightsail/errors/delete_bucket_access_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBucketAccessKeyErrorBody](amazon_lightsail/errors/delete_bucket_access_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bucket_access_keys(x_amz_target: XAmzTargetGetBucketAccessKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBucketAccessKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the existing access key IDs for the specified Amazon Lightsail bucket. This action does not return the secret access key value of an access key. You can get a secret access key only when you create it from the response of the CreateBucketAccessKey action. If you lose the secret access key, you must create a new access key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.get_bucket_access_keys(
    XAmzTargetGetBucketAccessKeys.LIGHTSAIL_20161128_GET_BUCKET_ACCESS_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketAccessKeysErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.get_bucket_access_keys(
    XAmzTargetGetBucketAccessKeys.LIGHTSAIL_20161128_GET_BUCKET_ACCESS_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketAccessKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBucketAccessKeysOrStr](amazon_lightsail/models/enums/x_amz_target_get_bucket_access_keys.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBucketAccessKeysErrorBody](amazon_lightsail/errors/get_bucket_access_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBucketAccessKeysErrorBody](amazon_lightsail/errors/get_bucket_access_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bucket_bundles(x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBucketBundlesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the bundles that you can apply to a Amazon Lightsail bucket. The bucket bundle specifies the monthly cost, storage quota, and data transfer quota for a bucket. Use the UpdateBucketBundle action to update the bundle for a bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.get_bucket_bundles(
    XAmzTargetGetBucketBundles.LIGHTSAIL_20161128_GET_BUCKET_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketBundlesErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.get_bucket_bundles(
    XAmzTargetGetBucketBundles.LIGHTSAIL_20161128_GET_BUCKET_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketBundlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBucketBundlesOrStr](amazon_lightsail/models/enums/x_amz_target_get_bucket_bundles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBucketBundlesErrorBody](amazon_lightsail/errors/get_bucket_bundles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBucketBundlesErrorBody](amazon_lightsail/errors/get_bucket_bundles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bucket_metric_data(x_amz_target: XAmzTargetGetBucketMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBucketMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data points of a specific metric for an Amazon Lightsail bucket. Metrics report the utilization of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket (including object versions) and the storage space used by those objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.get_bucket_metric_data(
    XAmzTargetGetBucketMetricData.LIGHTSAIL_20161128_GET_BUCKET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketMetricDataErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.get_bucket_metric_data(
    XAmzTargetGetBucketMetricData.LIGHTSAIL_20161128_GET_BUCKET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBucketMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_bucket_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBucketMetricDataErrorBody](amazon_lightsail/errors/get_bucket_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBucketMetricDataErrorBody](amazon_lightsail/errors/get_bucket_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_buckets(x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBucketsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more Amazon Lightsail buckets. The information returned includes the synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access feature for your Lightsail buckets. For more information about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.get_buckets(XAmzTargetGetBuckets.LIGHTSAIL_20161128_GET_BUCKETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketsErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.get_buckets(XAmzTargetGetBuckets.LIGHTSAIL_20161128_GET_BUCKETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBucketsOrStr](amazon_lightsail/models/enums/x_amz_target_get_buckets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBucketsErrorBody](amazon_lightsail/errors/get_buckets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBucketsErrorBody](amazon_lightsail/errors/get_buckets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_resource_access_for_bucket(x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetResourceAccessForBucketErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the Amazon Lightsail resources that can access the specified Lightsail bucket. Lightsail buckets currently support setting access for Lightsail instances in the same Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.set_resource_access_for_bucket(
    XAmzTargetSetResourceAccessForBucket.LIGHTSAIL_20161128_SET_RESOURCE_ACCESS_FOR_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetResourceAccessForBucketErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.set_resource_access_for_bucket(
    XAmzTargetSetResourceAccessForBucket.LIGHTSAIL_20161128_SET_RESOURCE_ACCESS_FOR_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetResourceAccessForBucketErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetResourceAccessForBucketOrStr](amazon_lightsail/models/enums/x_amz_target_set_resource_access_for_bucket.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [SetResourceAccessForBucketErrorBody](amazon_lightsail/errors/set_resource_access_for_bucket_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetResourceAccessForBucketErrorBody](amazon_lightsail/errors/set_resource_access_for_bucket_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_bucket(x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBucketErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Amazon Lightsail bucket. Use this action to update the configuration of an existing bucket, such as versioning, public accessibility, and the Amazon Web Services accounts that can access the bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.update_bucket(XAmzTargetUpdateBucket.LIGHTSAIL_20161128_UPDATE_BUCKET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBucketErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.update_bucket(
    XAmzTargetUpdateBucket.LIGHTSAIL_20161128_UPDATE_BUCKET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBucketErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBucketOrStr](amazon_lightsail/models/enums/x_amz_target_update_bucket.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateBucketErrorBody](amazon_lightsail/errors/update_bucket_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBucketErrorBody](amazon_lightsail/errors/update_bucket_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_bucket_bundle(x_amz_target: XAmzTargetUpdateBucketBundleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBucketBundleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the bundle, or storage plan, of an existing Amazon Lightsail bucket. A bucket bundle specifies the monthly cost, storage space, and data transfer quota for a bucket. You can update a bucket's bundle only one time within a monthly Amazon Web Services billing cycle. To determine if you can update a bucket's bundle, use the GetBuckets action. The ableToUpdateBundle parameter in the response will indicate whether you can currently update a bucket's bundle. Update a bucket's bundle if it's consistently going over its storage space or data transfer quota, or if a bucket's usage is consistently in the lower range of its storage space or data transfer quota. Due to the unpredictable usage fluctuations that a bucket might experience, we strongly recommend that you update a bucket's bundle only as a long-term strategy, instead of as a short-term, monthly cost-cutting measure. Choose a bucket bundle that will provide the bucket with ample storage space and data transfer for a long time to come.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.buckets.with_raw_response.update_bucket_bundle(
    XAmzTargetUpdateBucketBundle.LIGHTSAIL_20161128_UPDATE_BUCKET_BUNDLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBucketBundleErrorBody
```

**Async**

```python
result = await async_client.buckets.with_raw_response.update_bucket_bundle(
    XAmzTargetUpdateBucketBundle.LIGHTSAIL_20161128_UPDATE_BUCKET_BUNDLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBucketBundleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBucketBundleOrStr](amazon_lightsail/models/enums/x_amz_target_update_bucket_bundle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateBucketBundleErrorBody](amazon_lightsail/errors/update_bucket_bundle_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBucketBundleErrorBody](amazon_lightsail/errors/update_bucket_bundle_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Bundles

> Source: [Bundles](amazon_lightsail/apis/bundles.py)

<details>
<summary><code>def get_bundles(x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBundlesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the bundles that you can apply to an Amazon Lightsail instance when you create it. A bundle describes the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of storage space, and monthly network data transfer quota. Bundles are referred to as instance plans in the Lightsail console.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bundles.with_raw_response.get_bundles(
    XAmzTargetAmazonLightsailBundlesApi.LIGHTSAIL_20161128_GET_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBundlesErrorBody
```

**Async**

```python
result = await async_client.bundles.with_raw_response.get_bundles(
    XAmzTargetAmazonLightsailBundlesApi.LIGHTSAIL_20161128_GET_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBundlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailBundlesApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_bundles_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetBundlesErrorBody](amazon_lightsail/errors/get_bundles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBundlesErrorBody](amazon_lightsail/errors/get_bundles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Certificates

> Source: [Certificates](amazon_lightsail/apis/certificates.py)

<details>
<summary><code>def attach_certificate_to_distribution(x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachCertificateToDistributionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the us-east-1 Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.attach_certificate_to_distribution(
    XAmzTargetAmazonLightsailCertificatesApi.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachCertificateToDistributionErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.attach_certificate_to_distribution(
    XAmzTargetAmazonLightsailCertificatesApi.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachCertificateToDistributionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailCertificatesApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_certificates_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachCertificateToDistributionErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachCertificateToDistributionErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_load_balancer_tls_certificate(x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachLoadBalancerTlsCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). Once you create and validate your certificate, you can attach it to your load balancer. You can also use this API to rotate the certificates on your account. Use the AttachLoadBalancerTlsCertificate action with the non-attached certificate, and it will replace the existing one and become the attached certificate. The AttachLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.attach_load_balancer_tls_certificate(
    XAmzTargetAttachLoadBalancerTlsCertificate.LIGHTSAIL_20161128_ATTACH_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.attach_load_balancer_tls_certificate(
    XAmzTargetAttachLoadBalancerTlsCertificate.LIGHTSAIL_20161128_ATTACH_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerTlsCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAttachLoadBalancerTlsCertificateOrStr](amazon_lightsail/models/enums/x_amz_target_attach_load_balancer_tls_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/attach_load_balancer_tls_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/attach_load_balancer_tls_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_certificate(x_amz_target: XAmzTargetCreateCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a container service. After the certificate is valid, use the AttachCertificateToDistribution action to use the certificate and its domains with your distribution. Or use the UpdateContainerService action to use the certificate and its domains with your container service. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the us-east-1 Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.create_certificate(
    XAmzTargetCreateCertificate.LIGHTSAIL_20161128_CREATE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.create_certificate(
    XAmzTargetCreateCertificate.LIGHTSAIL_20161128_CREATE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCertificateOrStr](amazon_lightsail/models/enums/x_amz_target_create_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateCertificateErrorBody](amazon_lightsail/errors/create_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCertificateErrorBody](amazon_lightsail/errors/create_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_load_balancer_tls_certificate(x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoadBalancerTlsCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an SSL/TLS certificate for an Amazon Lightsail load balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). The CreateLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.create_load_balancer_tls_certificate(
    XAmzTargetCreateLoadBalancerTlsCertificate.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.create_load_balancer_tls_certificate(
    XAmzTargetCreateLoadBalancerTlsCertificate.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerTlsCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLoadBalancerTlsCertificateOrStr](amazon_lightsail/models/enums/x_amz_target_create_load_balancer_tls_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/create_load_balancer_tls_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/create_load_balancer_tls_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_certificate(x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution. Certificates that are currently attached to a distribution cannot be deleted. Use the DetachCertificateFromDistribution action to detach a certificate from a distribution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.delete_certificate(
    XAmzTargetDeleteCertificate.LIGHTSAIL_20161128_DELETE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.delete_certificate(
    XAmzTargetDeleteCertificate.LIGHTSAIL_20161128_DELETE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCertificateOrStr](amazon_lightsail/models/enums/x_amz_target_delete_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteCertificateErrorBody](amazon_lightsail/errors/delete_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCertificateErrorBody](amazon_lightsail/errors/delete_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_load_balancer_tls_certificate(x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoadBalancerTlsCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an SSL/TLS certificate associated with a Lightsail load balancer. The DeleteLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.delete_load_balancer_tls_certificate(
    XAmzTargetDeleteLoadBalancerTlsCertificate.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.delete_load_balancer_tls_certificate(
    XAmzTargetDeleteLoadBalancerTlsCertificate.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER_TLS_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerTlsCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLoadBalancerTlsCertificateOrStr](amazon_lightsail/models/enums/x_amz_target_delete_load_balancer_tls_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/delete_load_balancer_tls_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/delete_load_balancer_tls_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_certificate_from_distribution(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachCertificateFromDistributionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After the certificate is detached, your distribution stops accepting traffic for all of the domains that are associated with the certificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.detach_certificate_from_distribution(
    XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachCertificateFromDistributionErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.detach_certificate_from_distribution(
    XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachCertificateFromDistributionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachCertificateFromDistributionOrStr](amazon_lightsail/models/enums/x_amz_target_detach_certificate_from_distribution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachCertificateFromDistributionErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachCertificateFromDistributionErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_certificates(x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more Amazon Lightsail SSL/TLS certificates. To get a summary of a certificate, omit includeCertificateDetails from your request. The response will include only the certificate Amazon Resource Name (ARN), certificate name, domain name, and tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.get_certificates(
    XAmzTargetGetCertificates.LIGHTSAIL_20161128_GET_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCertificatesErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.get_certificates(
    XAmzTargetGetCertificates.LIGHTSAIL_20161128_GET_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCertificatesOrStr](amazon_lightsail/models/enums/x_amz_target_get_certificates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetCertificatesErrorBody](amazon_lightsail/errors/get_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCertificatesErrorBody](amazon_lightsail/errors/get_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_load_balancer_tls_certificates(x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoadBalancerTlsCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the TLS certificates that are associated with the specified Lightsail load balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). You can have a maximum of 2 certificates associated with a Lightsail load balancer. One is active and the other is inactive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.get_load_balancer_tls_certificates(
    XAmzTargetGetLoadBalancerTlsCertificates.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerTlsCertificatesErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.get_load_balancer_tls_certificates(
    XAmzTargetGetLoadBalancerTlsCertificates.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerTlsCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoadBalancerTlsCertificatesOrStr](amazon_lightsail/models/enums/x_amz_target_get_load_balancer_tls_certificates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetLoadBalancerTlsCertificatesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoadBalancerTlsCertificatesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContactMethods

> Source: [ContactMethods](amazon_lightsail/apis/contact_methods.py)

<details>
<summary><code>def create_contact_method(x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContactMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an email or SMS text message contact method. A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail. The create contact method operation supports tag-based access control via request tags. For more information, see the Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contact_methods.with_raw_response.create_contact_method(
    XAmzTargetAmazonLightsailContactMethodsApi.LIGHTSAIL_20161128_CREATE_CONTACT_METHOD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContactMethodErrorBody
```

**Async**

```python
result = await async_client.contact_methods.with_raw_response.create_contact_method(
    XAmzTargetAmazonLightsailContactMethodsApi.LIGHTSAIL_20161128_CREATE_CONTACT_METHOD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContactMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailContactMethodsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_contact_methods_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateContactMethodErrorBody](amazon_lightsail/errors/create_contact_method_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContactMethodErrorBody](amazon_lightsail/errors/create_contact_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact_method(x_amz_target: XAmzTargetDeleteContactMethodOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContactMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a contact method. A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contact_methods.with_raw_response.delete_contact_method(
    XAmzTargetDeleteContactMethod.LIGHTSAIL_20161128_DELETE_CONTACT_METHOD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactMethodErrorBody
```

**Async**

```python
result = await async_client.contact_methods.with_raw_response.delete_contact_method(
    XAmzTargetDeleteContactMethod.LIGHTSAIL_20161128_DELETE_CONTACT_METHOD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContactMethodOrStr](amazon_lightsail/models/enums/x_amz_target_delete_contact_method.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteContactMethodErrorBody](amazon_lightsail/errors/delete_contact_method_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContactMethodErrorBody](amazon_lightsail/errors/delete_contact_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_methods(x_amz_target: XAmzTargetGetContactMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContactMethodsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the configured contact methods. Specify a protocol in your request to return information about a specific contact method. A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contact_methods.with_raw_response.get_contact_methods(
    XAmzTargetGetContactMethods.LIGHTSAIL_20161128_GET_CONTACT_METHODS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactMethodsErrorBody
```

**Async**

```python
result = await async_client.contact_methods.with_raw_response.get_contact_methods(
    XAmzTargetGetContactMethods.LIGHTSAIL_20161128_GET_CONTACT_METHODS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactMethodsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContactMethodsOrStr](amazon_lightsail/models/enums/x_amz_target_get_contact_methods.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContactMethodsErrorBody](amazon_lightsail/errors/get_contact_methods_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContactMethodsErrorBody](amazon_lightsail/errors/get_contact_methods_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_contact_method_verification(x_amz_target: XAmzTargetSendContactMethodVerificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SendContactMethodVerificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a verification request to an email contact method to ensure it's owned by the requester. SMS contact methods don't need to be verified. A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail. A verification request is sent to the contact method when you initially create it. Use this action to send another verification request if a previous verification request was deleted, or has expired. Notifications are not sent to an email contact method until after it is verified, and confirmed as valid.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contact_methods.with_raw_response.send_contact_method_verification(
    XAmzTargetSendContactMethodVerification.LIGHTSAIL_20161128_SEND_CONTACT_METHOD_VERIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendContactMethodVerificationErrorBody
```

**Async**

```python
result = await async_client.contact_methods.with_raw_response.send_contact_method_verification(
    XAmzTargetSendContactMethodVerification.LIGHTSAIL_20161128_SEND_CONTACT_METHOD_VERIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendContactMethodVerificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSendContactMethodVerificationOrStr](amazon_lightsail/models/enums/x_amz_target_send_contact_method_verification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [SendContactMethodVerificationErrorBody](amazon_lightsail/errors/send_contact_method_verification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SendContactMethodVerificationErrorBody](amazon_lightsail/errors/send_contact_method_verification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContainerServices

> Source: [ContainerServices](amazon_lightsail/apis/container_services.py)

<details>
<summary><code>def create_container_service(x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Lightsail container service. A Lightsail container service is a compute resource to which you can deploy containers. For more information, see Container services in Amazon Lightsail in the Lightsail Dev Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.create_container_service(
    XAmzTargetAmazonLightsailContainerServicesApi.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.create_container_service(
    XAmzTargetAmazonLightsailContainerServicesApi.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailContainerServicesApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_container_services_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateContainerServiceErrorBody](amazon_lightsail/errors/create_container_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerServiceErrorBody](amazon_lightsail/errors/create_container_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_container_service_deployment(x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerServiceDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a deployment for your Amazon Lightsail container service. A deployment specifies the containers that will be launched on the container service and their settings, such as the ports to open, the environment variables to apply, and the launch command to run. It also specifies the container that will serve as the public endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check configuration. You can deploy containers to your container service using container images from a public registry such as Amazon ECR Public, or from your local machine. For more information, see Creating container images for your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.create_container_service_deployment(
    XAmzTargetCreateContainerServiceDeployment.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceDeploymentErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.create_container_service_deployment(
    XAmzTargetCreateContainerServiceDeployment.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateContainerServiceDeploymentOrStr](amazon_lightsail/models/enums/x_amz_target_create_container_service_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateContainerServiceDeploymentErrorBody](amazon_lightsail/errors/create_container_service_deployment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerServiceDeploymentErrorBody](amazon_lightsail/errors/create_container_service_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_container_service_registry_login(x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerServiceRegistryLoginErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local machine. After you're logged in, you can use the native Docker commands to push your local container images to the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail container service. The log in credentials expire 12 hours after they are created, at which point you will need to create a new set of log in credentials. You can only push container images to the container service registry of your Lightsail account. You cannot pull container images or perform any other container image management actions on the container service registry. After you push your container images to the container image registry of your Lightsail account, use the RegisterContainerImage action to register the pushed images to a specific Lightsail container service. This action is not required if you install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Dev

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.create_container_service_registry_login(
    XAmzTargetCreateContainerServiceRegistryLogin.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_REGISTRY_LOGIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceRegistryLoginErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.create_container_service_registry_login(
    XAmzTargetCreateContainerServiceRegistryLogin.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_REGISTRY_LOGIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerServiceRegistryLoginErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateContainerServiceRegistryLoginOrStr](amazon_lightsail/models/enums/x_amz_target_create_container_service_registry_login.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateContainerServiceRegistryLoginErrorBody](amazon_lightsail/errors/create_container_service_registry_login_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerServiceRegistryLoginErrorBody](amazon_lightsail/errors/create_container_service_registry_login_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_container_image(x_amz_target: XAmzTargetDeleteContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContainerImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a container image that is registered to your Amazon Lightsail container service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.delete_container_image(
    XAmzTargetDeleteContainerImage.LIGHTSAIL_20161128_DELETE_CONTAINER_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerImageErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.delete_container_image(
    XAmzTargetDeleteContainerImage.LIGHTSAIL_20161128_DELETE_CONTAINER_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContainerImageOrStr](amazon_lightsail/models/enums/x_amz_target_delete_container_image.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteContainerImageErrorBody](amazon_lightsail/errors/delete_container_image_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContainerImageErrorBody](amazon_lightsail/errors/delete_container_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_container_service(x_amz_target: XAmzTargetDeleteContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContainerServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes your Amazon Lightsail container service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.delete_container_service(
    XAmzTargetDeleteContainerService.LIGHTSAIL_20161128_DELETE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerServiceErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.delete_container_service(
    XAmzTargetDeleteContainerService.LIGHTSAIL_20161128_DELETE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContainerServiceOrStr](amazon_lightsail/models/enums/x_amz_target_delete_container_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteContainerServiceErrorBody](amazon_lightsail/errors/delete_container_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContainerServiceErrorBody](amazon_lightsail/errors/delete_container_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_api_metadata(x_amz_target: XAmzTargetGetContainerApiMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerApiMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control (lightsailctl) plugin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_api_metadata(
    XAmzTargetGetContainerApiMetadata.LIGHTSAIL_20161128_GET_CONTAINER_API_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerApiMetadataErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_api_metadata(
    XAmzTargetGetContainerApiMetadata.LIGHTSAIL_20161128_GET_CONTAINER_API_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerApiMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerApiMetadataOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_api_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerApiMetadataErrorBody](amazon_lightsail/errors/get_container_api_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerApiMetadataErrorBody](amazon_lightsail/errors/get_container_api_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_images(x_amz_target: XAmzTargetGetContainerImagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerImagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the container images that are registered to your Amazon Lightsail container service. If you created a deployment on your Lightsail container service that uses container images from a public registry like Docker Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail container service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_images(
    XAmzTargetGetContainerImages.LIGHTSAIL_20161128_GET_CONTAINER_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerImagesErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_images(
    XAmzTargetGetContainerImages.LIGHTSAIL_20161128_GET_CONTAINER_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerImagesOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_images.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerImagesErrorBody](amazon_lightsail/errors/get_container_images_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerImagesErrorBody](amazon_lightsail/errors/get_container_images_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_log(x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerLogErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the log events of a container of your Amazon Lightsail container service. If your container service has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified container are merged from all nodes on your container service. Container logs are retained for a certain amount of time. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_log(
    XAmzTargetGetContainerLog.LIGHTSAIL_20161128_GET_CONTAINER_LOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerLogErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_log(
    XAmzTargetGetContainerLog.LIGHTSAIL_20161128_GET_CONTAINER_LOG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerLogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerLogOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_log.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerLogErrorBody](amazon_lightsail/errors/get_container_log_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerLogErrorBody](amazon_lightsail/errors/get_container_log_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_service_deployments(x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerServiceDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the deployments for your Amazon Lightsail container service A deployment specifies the settings, such as the ports and launch command, of containers that are deployed to your container service. The deployments are ordered by version in ascending order. The newest version is listed at the top of the response. A set number of deployments are kept before the oldest one is replaced with the newest one. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_service_deployments(
    XAmzTargetGetContainerServiceDeployments.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServiceDeploymentsErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_service_deployments(
    XAmzTargetGetContainerServiceDeployments.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServiceDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerServiceDeploymentsOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_service_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerServiceDeploymentsErrorBody](amazon_lightsail/errors/get_container_service_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerServiceDeploymentsErrorBody](amazon_lightsail/errors/get_container_service_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_service_metric_data(x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerServiceMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data points of a specific metric of your Amazon Lightsail container service. Metrics report the utilization of your resources. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_service_metric_data(
    XAmzTargetGetContainerServiceMetricData.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServiceMetricDataErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_service_metric_data(
    XAmzTargetGetContainerServiceMetricData.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServiceMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerServiceMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_service_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerServiceMetricDataErrorBody](amazon_lightsail/errors/get_container_service_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerServiceMetricDataErrorBody](amazon_lightsail/errors/get_container_service_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_service_powers(x_amz_target: XAmzTargetGetContainerServicePowersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerServicePowersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of powers that can be specified for your Amazon Lightsail container services. The power specifies the amount of memory, the number of vCPUs, and the base price of the container service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_service_powers(
    XAmzTargetGetContainerServicePowers.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_POWERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServicePowersErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_service_powers(
    XAmzTargetGetContainerServicePowers.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_POWERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServicePowersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerServicePowersOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_service_powers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerServicePowersErrorBody](amazon_lightsail/errors/get_container_service_powers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerServicePowersErrorBody](amazon_lightsail/errors/get_container_service_powers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_container_services(x_amz_target: XAmzTargetGetContainerServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContainerServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more of your Amazon Lightsail container services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.get_container_services(
    XAmzTargetGetContainerServices.LIGHTSAIL_20161128_GET_CONTAINER_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServicesErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.get_container_services(
    XAmzTargetGetContainerServices.LIGHTSAIL_20161128_GET_CONTAINER_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContainerServicesOrStr](amazon_lightsail/models/enums/x_amz_target_get_container_services.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetContainerServicesErrorBody](amazon_lightsail/errors/get_container_services_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContainerServicesErrorBody](amazon_lightsail/errors/get_container_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_container_image(x_amz_target: XAmzTargetRegisterContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterContainerImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a container image to your Amazon Lightsail container service. This action is not required if you install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.register_container_image(
    XAmzTargetRegisterContainerImage.LIGHTSAIL_20161128_REGISTER_CONTAINER_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterContainerImageErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.register_container_image(
    XAmzTargetRegisterContainerImage.LIGHTSAIL_20161128_REGISTER_CONTAINER_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterContainerImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterContainerImageOrStr](amazon_lightsail/models/enums/x_amz_target_register_container_image.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [RegisterContainerImageErrorBody](amazon_lightsail/errors/register_container_image_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterContainerImageErrorBody](amazon_lightsail/errors/register_container_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_service(x_amz_target: XAmzTargetUpdateContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of your Amazon Lightsail container service, such as its power, scale, and public domain names.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_services.with_raw_response.update_container_service(
    XAmzTargetUpdateContainerService.LIGHTSAIL_20161128_UPDATE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerServiceErrorBody
```

**Async**

```python
result = await async_client.container_services.with_raw_response.update_container_service(
    XAmzTargetUpdateContainerService.LIGHTSAIL_20161128_UPDATE_CONTAINER_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerServiceOrStr](amazon_lightsail/models/enums/x_amz_target_update_container_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateContainerServiceErrorBody](amazon_lightsail/errors/update_container_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerServiceErrorBody](amazon_lightsail/errors/update_container_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CostEstimateApi

> Source: [CostEstimateApi](amazon_lightsail/apis/cost_estimate_api.py)

<details>
<summary><code>def get_cost_estimate(x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for a resource that has been deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_estimate_api.with_raw_response.get_cost_estimate(
    XAmzTargetAmazonLightsailCostEstimateApi.LIGHTSAIL_20161128_GET_COST_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostEstimateErrorBody
```

**Async**

```python
result = await async_client.cost_estimate_api.with_raw_response.get_cost_estimate(
    XAmzTargetAmazonLightsailCostEstimateApi.LIGHTSAIL_20161128_GET_COST_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailCostEstimateApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_cost_estimate_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetCostEstimateErrorBody](amazon_lightsail/errors/get_cost_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostEstimateErrorBody](amazon_lightsail/errors/get_cost_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Distributions

> Source: [Distributions](amazon_lightsail/apis/distributions.py)

<details>
<summary><code>def attach_certificate_to_distribution2(x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachCertificateToDistribution2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the us-east-1 Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.attach_certificate_to_distribution2(
    XAmzTargetAttachCertificateToDistribution.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachCertificateToDistribution2ErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.attach_certificate_to_distribution2(
    XAmzTargetAttachCertificateToDistribution.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachCertificateToDistribution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAttachCertificateToDistributionOrStr](amazon_lightsail/models/enums/x_amz_target_attach_certificate_to_distribution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachCertificateToDistribution2ErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachCertificateToDistribution2ErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_distribution(x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDistributionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Lightsail content delivery network (CDN) distribution. A distribution is a globally distributed network of caching servers that improve the performance of your website or web application hosted on a Lightsail instance. For more information, see Content delivery networks in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.create_distribution(
    XAmzTargetAmazonLightsailDistributionsApi.LIGHTSAIL_20161128_CREATE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDistributionErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.create_distribution(
    XAmzTargetAmazonLightsailDistributionsApi.LIGHTSAIL_20161128_CREATE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDistributionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailDistributionsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_distributions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDistributionErrorBody](amazon_lightsail/errors/create_distribution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDistributionErrorBody](amazon_lightsail/errors/create_distribution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_distribution(x_amz_target: XAmzTargetDeleteDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDistributionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes your Amazon Lightsail content delivery network (CDN) distribution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.delete_distribution(
    XAmzTargetDeleteDistribution.LIGHTSAIL_20161128_DELETE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDistributionErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.delete_distribution(
    XAmzTargetDeleteDistribution.LIGHTSAIL_20161128_DELETE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDistributionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDistributionOrStr](amazon_lightsail/models/enums/x_amz_target_delete_distribution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteDistributionErrorBody](amazon_lightsail/errors/delete_distribution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDistributionErrorBody](amazon_lightsail/errors/delete_distribution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_certificate_from_distribution2(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachCertificateFromDistribution2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After the certificate is detached, your distribution stops accepting traffic for all of the domains that are associated with the certificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.detach_certificate_from_distribution2(
    XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachCertificateFromDistribution2ErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.detach_certificate_from_distribution2(
    XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachCertificateFromDistribution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachCertificateFromDistributionOrStr](amazon_lightsail/models/enums/x_amz_target_detach_certificate_from_distribution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachCertificateFromDistribution2ErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachCertificateFromDistribution2ErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_distribution_bundles(x_amz_target: XAmzTargetGetDistributionBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDistributionBundlesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN) distributions. A distribution bundle specifies the monthly network transfer quota and monthly cost of your distribution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.get_distribution_bundles(
    XAmzTargetGetDistributionBundles.LIGHTSAIL_20161128_GET_DISTRIBUTION_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionBundlesErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.get_distribution_bundles(
    XAmzTargetGetDistributionBundles.LIGHTSAIL_20161128_GET_DISTRIBUTION_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionBundlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDistributionBundlesOrStr](amazon_lightsail/models/enums/x_amz_target_get_distribution_bundles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDistributionBundlesErrorBody](amazon_lightsail/errors/get_distribution_bundles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDistributionBundlesErrorBody](amazon_lightsail/errors/get_distribution_bundles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_distribution_latest_cache_reset(x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDistributionLatestCacheResetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery network (CDN) distribution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.get_distribution_latest_cache_reset(
    XAmzTargetGetDistributionLatestCacheReset.LIGHTSAIL_20161128_GET_DISTRIBUTION_LATEST_CACHE_RESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionLatestCacheResetErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.get_distribution_latest_cache_reset(
    XAmzTargetGetDistributionLatestCacheReset.LIGHTSAIL_20161128_GET_DISTRIBUTION_LATEST_CACHE_RESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionLatestCacheResetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDistributionLatestCacheResetOrStr](amazon_lightsail/models/enums/x_amz_target_get_distribution_latest_cache_reset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDistributionLatestCacheResetErrorBody](amazon_lightsail/errors/get_distribution_latest_cache_reset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDistributionLatestCacheResetErrorBody](amazon_lightsail/errors/get_distribution_latest_cache_reset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_distribution_metric_data(x_amz_target: XAmzTargetGetDistributionMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDistributionMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN) distribution. Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.get_distribution_metric_data(
    XAmzTargetGetDistributionMetricData.LIGHTSAIL_20161128_GET_DISTRIBUTION_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionMetricDataErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.get_distribution_metric_data(
    XAmzTargetGetDistributionMetricData.LIGHTSAIL_20161128_GET_DISTRIBUTION_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDistributionMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_distribution_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDistributionMetricDataErrorBody](amazon_lightsail/errors/get_distribution_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDistributionMetricDataErrorBody](amazon_lightsail/errors/get_distribution_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_distributions(x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDistributionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.get_distributions(
    XAmzTargetGetDistributions.LIGHTSAIL_20161128_GET_DISTRIBUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionsErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.get_distributions(
    XAmzTargetGetDistributions.LIGHTSAIL_20161128_GET_DISTRIBUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDistributionsOrStr](amazon_lightsail/models/enums/x_amz_target_get_distributions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDistributionsErrorBody](amazon_lightsail/errors/get_distributions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDistributionsErrorBody](amazon_lightsail/errors/get_distributions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_distribution_cache(x_amz_target: XAmzTargetResetDistributionCacheOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetDistributionCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes currently cached content from your Amazon Lightsail content delivery network (CDN) distribution. After resetting the cache, the next time a content request is made, your distribution pulls, serves, and caches it from the origin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.reset_distribution_cache(
    XAmzTargetResetDistributionCache.LIGHTSAIL_20161128_RESET_DISTRIBUTION_CACHE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDistributionCacheErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.reset_distribution_cache(
    XAmzTargetResetDistributionCache.LIGHTSAIL_20161128_RESET_DISTRIBUTION_CACHE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDistributionCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResetDistributionCacheOrStr](amazon_lightsail/models/enums/x_amz_target_reset_distribution_cache.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [ResetDistributionCacheErrorBody](amazon_lightsail/errors/reset_distribution_cache_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetDistributionCacheErrorBody](amazon_lightsail/errors/reset_distribution_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_distribution(x_amz_target: XAmzTargetUpdateDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDistributionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Amazon Lightsail content delivery network (CDN) distribution. Use this action to update the configuration of your existing distribution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.update_distribution(
    XAmzTargetUpdateDistribution.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.update_distribution(
    XAmzTargetUpdateDistribution.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDistributionOrStr](amazon_lightsail/models/enums/x_amz_target_update_distribution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateDistributionErrorBody](amazon_lightsail/errors/update_distribution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDistributionErrorBody](amazon_lightsail/errors/update_distribution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_distribution_bundle(x_amz_target: XAmzTargetUpdateDistributionBundleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDistributionBundleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the bundle of your Amazon Lightsail content delivery network (CDN) distribution. A distribution bundle specifies the monthly network transfer quota and monthly cost of your distribution. Update your distribution's bundle if your distribution is going over its monthly network transfer quota and is incurring an overage fee. You can update your distribution's bundle only one time within your monthly Amazon Web Services billing cycle. To determine if you can update your distribution's bundle, use the GetDistributions action. The ableToUpdateBundle parameter in the result will indicate whether you can currently update your distribution's bundle.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.distributions.with_raw_response.update_distribution_bundle(
    XAmzTargetUpdateDistributionBundle.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION_BUNDLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionBundleErrorBody
```

**Async**

```python
result = await async_client.distributions.with_raw_response.update_distribution_bundle(
    XAmzTargetUpdateDistributionBundle.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION_BUNDLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionBundleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDistributionBundleOrStr](amazon_lightsail/models/enums/x_amz_target_update_distribution_bundle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateDistributionBundleErrorBody](amazon_lightsail/errors/update_distribution_bundle_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDistributionBundleErrorBody](amazon_lightsail/errors/update_distribution_bundle_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domains

> Source: [Domains](amazon_lightsail/apis/domains.py)

<details>
<summary><code>def create_domain(x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain resource for the specified domain (example.com). The create domain operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain(
    XAmzTargetAmazonLightsailDomainsApi.LIGHTSAIL_20161128_CREATE_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain(
    XAmzTargetAmazonLightsailDomainsApi.LIGHTSAIL_20161128_CREATE_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailDomainsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_domains_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDomainErrorBody](amazon_lightsail/errors/create_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](amazon_lightsail/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_domain_entry(x_amz_target: XAmzTargetCreateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDomainEntryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text (TXT). The create domain entry operation supports tag-based access control via resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain_entry(
    XAmzTargetCreateDomainEntry.LIGHTSAIL_20161128_CREATE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainEntryErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain_entry(
    XAmzTargetCreateDomainEntry.LIGHTSAIL_20161128_CREATE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainEntryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDomainEntryOrStr](amazon_lightsail/models/enums/x_amz_target_create_domain_entry.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDomainEntryErrorBody](amazon_lightsail/errors/create_domain_entry_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDomainEntryErrorBody](amazon_lightsail/errors/create_domain_entry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified domain recordset and all of its domain records. The delete domain operation supports tag-based access control via resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain(XAmzTargetDeleteDomain.LIGHTSAIL_20161128_DELETE_DOMAIN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain(
    XAmzTargetDeleteDomain.LIGHTSAIL_20161128_DELETE_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDomainOrStr](amazon_lightsail/models/enums/x_amz_target_delete_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteDomainErrorBody](amazon_lightsail/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](amazon_lightsail/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_entry(x_amz_target: XAmzTargetDeleteDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDomainEntryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific domain entry. The delete domain entry operation supports tag-based access control via resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain_entry(
    XAmzTargetDeleteDomainEntry.LIGHTSAIL_20161128_DELETE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainEntryErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain_entry(
    XAmzTargetDeleteDomainEntry.LIGHTSAIL_20161128_DELETE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainEntryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDomainEntryOrStr](amazon_lightsail/models/enums/x_amz_target_delete_domain_entry.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteDomainEntryErrorBody](amazon_lightsail/errors/delete_domain_entry_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDomainEntryErrorBody](amazon_lightsail/errors/delete_domain_entry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain(x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific domain recordset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domain(XAmzTargetGetDomain.LIGHTSAIL_20161128_GET_DOMAIN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domain(XAmzTargetGetDomain.LIGHTSAIL_20161128_GET_DOMAIN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDomainOrStr](amazon_lightsail/models/enums/x_amz_target_get_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDomainErrorBody](amazon_lightsail/errors/get_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDomainErrorBody](amazon_lightsail/errors/get_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domains(x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all domains in the user's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domains(XAmzTargetGetDomains.LIGHTSAIL_20161128_GET_DOMAINS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domains(XAmzTargetGetDomains.LIGHTSAIL_20161128_GET_DOMAINS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDomainsOrStr](amazon_lightsail/models/enums/x_amz_target_get_domains.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDomainsErrorBody](amazon_lightsail/errors/get_domains_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDomainsErrorBody](amazon_lightsail/errors/get_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_entry(x_amz_target: XAmzTargetUpdateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDomainEntryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a domain recordset after it is created. The update domain entry operation supports tag-based access control via resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.update_domain_entry(
    XAmzTargetUpdateDomainEntry.LIGHTSAIL_20161128_UPDATE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainEntryErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.update_domain_entry(
    XAmzTargetUpdateDomainEntry.LIGHTSAIL_20161128_UPDATE_DOMAIN_ENTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainEntryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDomainEntryOrStr](amazon_lightsail/models/enums/x_amz_target_update_domain_entry.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateDomainEntryErrorBody](amazon_lightsail/errors/update_domain_entry_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDomainEntryErrorBody](amazon_lightsail/errors/update_domain_entry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Instances

> Source: [Instances](amazon_lightsail/apis/instances.py)

<details>
<summary><code>def attach_instances_to_load_balancer(x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachInstancesToLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to the load balancer and the health check status is available. The attach instances to load balancer operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.attach_instances_to_load_balancer(
    XAmzTargetAmazonLightsailInstancesApi.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesToLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.attach_instances_to_load_balancer(
    XAmzTargetAmazonLightsailInstancesApi.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesToLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailInstancesApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_instances_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachInstancesToLoadBalancerErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachInstancesToLoadBalancerErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def close_instance_public_ports(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CloseInstancePublicPortsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based access control via resource tags applied to the resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.close_instance_public_ports(
    XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloseInstancePublicPortsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.close_instance_public_ports(
    XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloseInstancePublicPortsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCloseInstancePublicPortsOrStr](amazon_lightsail/models/enums/x_amz_target_close_instance_public_ports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CloseInstancePublicPortsErrorBody](amazon_lightsail/errors/close_instance_public_ports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CloseInstancePublicPortsErrorBody](amazon_lightsail/errors/close_instance_public_ports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instances(x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one or more Amazon Lightsail instances. The create instances operation supports tag-based access control via request tags. For more information, see the Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.create_instances(
    XAmzTargetCreateInstances.LIGHTSAIL_20161128_CREATE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.create_instances(
    XAmzTargetCreateInstances.LIGHTSAIL_20161128_CREATE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstancesOrStr](amazon_lightsail/models/enums/x_amz_target_create_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateInstancesErrorBody](amazon_lightsail/errors/create_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstancesErrorBody](amazon_lightsail/errors/create_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instances_from_snapshot(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstancesFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances from snapshot operation supports tag-based access control via request tags and resource tags applied to the resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.create_instances_from_snapshot(
    XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.create_instances_from_snapshot(
    XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstancesFromSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_instances_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateInstancesFromSnapshotErrorBody](amazon_lightsail/errors/create_instances_from_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstancesFromSnapshotErrorBody](amazon_lightsail/errors/create_instances_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance(x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon Lightsail instance. The delete instance operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.delete_instance(XAmzTargetDeleteInstance.LIGHTSAIL_20161128_DELETE_INSTANCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.delete_instance(
    XAmzTargetDeleteInstance.LIGHTSAIL_20161128_DELETE_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_delete_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteInstanceErrorBody](amazon_lightsail/errors/delete_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInstanceErrorBody](amazon_lightsail/errors/delete_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_instances_from_load_balancer(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachInstancesFromLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are no longer needed before they are detached from the load balancer. The detach instances from load balancer operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.detach_instances_from_load_balancer(
    XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesFromLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.detach_instances_from_load_balancer(
    XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesFromLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachInstancesFromLoadBalancerOrStr](amazon_lightsail/models/enums/x_amz_target_detach_instances_from_load_balancer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachInstancesFromLoadBalancerErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachInstancesFromLoadBalancerErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance(x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific Amazon Lightsail instance, which is a virtual private server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance(XAmzTargetGetInstance.LIGHTSAIL_20161128_GET_INSTANCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance(
    XAmzTargetGetInstance.LIGHTSAIL_20161128_GET_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceErrorBody](amazon_lightsail/errors/get_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceErrorBody](amazon_lightsail/errors/get_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_access_details(x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceAccessDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance. The get instance access details operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance_access_details(
    XAmzTargetGetInstanceAccessDetails.LIGHTSAIL_20161128_GET_INSTANCE_ACCESS_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceAccessDetailsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance_access_details(
    XAmzTargetGetInstanceAccessDetails.LIGHTSAIL_20161128_GET_INSTANCE_ACCESS_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceAccessDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceAccessDetailsOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_access_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceAccessDetailsErrorBody](amazon_lightsail/errors/get_instance_access_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceAccessDetailsErrorBody](amazon_lightsail/errors/get_instance_access_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_metric_data(x_amz_target: XAmzTargetGetInstanceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data points for the specified Amazon Lightsail instance metric, given an instance name. Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance_metric_data(
    XAmzTargetGetInstanceMetricData.LIGHTSAIL_20161128_GET_INSTANCE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceMetricDataErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance_metric_data(
    XAmzTargetGetInstanceMetricData.LIGHTSAIL_20161128_GET_INSTANCE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceMetricDataErrorBody](amazon_lightsail/errors/get_instance_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceMetricDataErrorBody](amazon_lightsail/errors/get_instance_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_port_states(x_amz_target: XAmzTargetGetInstancePortStatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstancePortStatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to connect to the instance through the ports, and the protocol.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance_port_states(
    XAmzTargetGetInstancePortStates.LIGHTSAIL_20161128_GET_INSTANCE_PORT_STATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancePortStatesErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance_port_states(
    XAmzTargetGetInstancePortStates.LIGHTSAIL_20161128_GET_INSTANCE_PORT_STATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancePortStatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstancePortStatesOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_port_states.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstancePortStatesErrorBody](amazon_lightsail/errors/get_instance_port_states_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstancePortStatesErrorBody](amazon_lightsail/errors/get_instance_port_states_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_state(x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceStateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the state of a specific instance. Works on one instance at a time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance_state(
    XAmzTargetGetInstanceState.LIGHTSAIL_20161128_GET_INSTANCE_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceStateErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance_state(
    XAmzTargetGetInstanceState.LIGHTSAIL_20161128_GET_INSTANCE_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceStateOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceStateErrorBody](amazon_lightsail/errors/get_instance_state_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceStateErrorBody](amazon_lightsail/errors/get_instance_state_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instances(x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all Amazon Lightsail virtual private servers, or instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instances(XAmzTargetGetInstances.LIGHTSAIL_20161128_GET_INSTANCES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancesErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instances(
    XAmzTargetGetInstances.LIGHTSAIL_20161128_GET_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstancesOrStr](amazon_lightsail/models/enums/x_amz_target_get_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstancesErrorBody](amazon_lightsail/errors/get_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstancesErrorBody](amazon_lightsail/errors/get_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def open_instance_public_ports(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, OpenInstancePublicPortsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access control via resource tags applied to the resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.open_instance_public_ports(
    XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenInstancePublicPortsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.open_instance_public_ports(
    XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenInstancePublicPortsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOpenInstancePublicPortsOrStr](amazon_lightsail/models/enums/x_amz_target_open_instance_public_ports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [OpenInstancePublicPortsErrorBody](amazon_lightsail/errors/open_instance_public_ports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[OpenInstancePublicPortsErrorBody](amazon_lightsail/errors/open_instance_public_ports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_instance_public_ports(x_amz_target: XAmzTargetPutInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutInstancePublicPortsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to the instance through the ports, and the protocol. This action also closes all currently open ports that are not included in the request. Include all of the ports and the protocols you want to open in your PutInstancePublicPortsrequest. Or use the OpenInstancePublicPorts action to open ports without closing currently open ports. The PutInstancePublicPorts action supports tag-based access control via resource tags applied to the resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.put_instance_public_ports(
    XAmzTargetPutInstancePublicPorts.LIGHTSAIL_20161128_PUT_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInstancePublicPortsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.put_instance_public_ports(
    XAmzTargetPutInstancePublicPorts.LIGHTSAIL_20161128_PUT_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInstancePublicPortsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutInstancePublicPortsOrStr](amazon_lightsail/models/enums/x_amz_target_put_instance_public_ports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [PutInstancePublicPortsErrorBody](amazon_lightsail/errors/put_instance_public_ports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutInstancePublicPortsErrorBody](amazon_lightsail/errors/put_instance_public_ports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_instance(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts a specific instance. The reboot instance operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.reboot_instance(XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.reboot_instance(
    XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_reboot_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [RebootInstanceErrorBody](amazon_lightsail/errors/reboot_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootInstanceErrorBody](amazon_lightsail/errors/reboot_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def setup_instance_https(x_amz_target: XAmzTargetSetupInstanceHttpsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetupInstanceHttpsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an SSL/TLS certificate that secures traffic for your website. After the certificate is created, it is installed on the specified Lightsail instance. If you provide more than one domain name in the request, at least one name must be less than or equal to 63 characters in length.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.setup_instance_https(
    XAmzTargetSetupInstanceHttps.LIGHTSAIL_20161128_SETUP_INSTANCE_HTTPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetupInstanceHttpsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.setup_instance_https(
    XAmzTargetSetupInstanceHttps.LIGHTSAIL_20161128_SETUP_INSTANCE_HTTPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetupInstanceHttpsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetupInstanceHttpsOrStr](amazon_lightsail/models/enums/x_amz_target_setup_instance_https.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [SetupInstanceHttpsErrorBody](amazon_lightsail/errors/setup_instance_https_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetupInstanceHttpsErrorBody](amazon_lightsail/errors/setup_instance_https_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_instance(x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a specific Amazon Lightsail instance from a stopped state. To restart an instance, use the reboot instance operation. When you start a stopped instance, Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and starting an instance, create a static IP address and attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The start instance operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.start_instance(XAmzTargetStartInstance.LIGHTSAIL_20161128_START_INSTANCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.start_instance(
    XAmzTargetStartInstance.LIGHTSAIL_20161128_START_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_start_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StartInstanceErrorBody](amazon_lightsail/errors/start_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartInstanceErrorBody](amazon_lightsail/errors/start_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_instance(x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a specific Amazon Lightsail instance that is currently running. When you start a stopped instance, Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and starting an instance, create a static IP address and attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The stop instance operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.stop_instance(XAmzTargetStopInstance.LIGHTSAIL_20161128_STOP_INSTANCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.stop_instance(
    XAmzTargetStopInstance.LIGHTSAIL_20161128_STOP_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_stop_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StopInstanceErrorBody](amazon_lightsail/errors/stop_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopInstanceErrorBody](amazon_lightsail/errors/stop_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_instance_metadata_options(x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateInstanceMetadataOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the Amazon Lightsail instance metadata parameters on a running or stopped instance. When you modify the parameters on a running instance, the GetInstance or GetInstances API operation initially responds with a state of pending. After the parameter modifications are successfully applied, the state changes to applied in subsequent GetInstance or GetInstances API calls. For more information, see Use IMDSv2 with an Amazon Lightsail instance in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.update_instance_metadata_options(
    XAmzTargetUpdateInstanceMetadataOptions.LIGHTSAIL_20161128_UPDATE_INSTANCE_METADATA_OPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceMetadataOptionsErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.update_instance_metadata_options(
    XAmzTargetUpdateInstanceMetadataOptions.LIGHTSAIL_20161128_UPDATE_INSTANCE_METADATA_OPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceMetadataOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInstanceMetadataOptionsOrStr](amazon_lightsail/models/enums/x_amz_target_update_instance_metadata_options.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateInstanceMetadataOptionsErrorBody](amazon_lightsail/errors/update_instance_metadata_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateInstanceMetadataOptionsErrorBody](amazon_lightsail/errors/update_instance_metadata_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Keypairs

> Source: [Keypairs](amazon_lightsail/apis/keypairs.py)

<details>
<summary><code>def create_key_pair(x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom SSH key pair that you can use with an Amazon Lightsail instance. Use the DownloadDefaultKeyPair action to create a Lightsail default key pair in an Amazon Web Services Region where a default key pair does not currently exist. The create key pair operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.create_key_pair(
    XAmzTargetAmazonLightsailKeypairsApi.LIGHTSAIL_20161128_CREATE_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyPairErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.create_key_pair(
    XAmzTargetAmazonLightsailKeypairsApi.LIGHTSAIL_20161128_CREATE_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailKeypairsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_keypairs_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateKeyPairErrorBody](amazon_lightsail/errors/create_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateKeyPairErrorBody](amazon_lightsail/errors/create_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_key_pair(x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified key pair by removing the public key from Amazon Lightsail. You can delete key pairs that were created using the ImportKeyPair and CreateKeyPair actions, as well as the Lightsail default key pair. A new default key pair will not be created unless you launch an instance without specifying a custom key pair, or you call the DownloadDefaultKeyPair API. The delete key pair operation supports tag-based access control via resource tags applied to the resource identified by key pair name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.delete_key_pair(XAmzTargetDeleteKeyPair.LIGHTSAIL_20161128_DELETE_KEY_PAIR)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyPairErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.delete_key_pair(
    XAmzTargetDeleteKeyPair.LIGHTSAIL_20161128_DELETE_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteKeyPairOrStr](amazon_lightsail/models/enums/x_amz_target_delete_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteKeyPairErrorBody](amazon_lightsail/errors/delete_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteKeyPairErrorBody](amazon_lightsail/errors/delete_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def download_default_key_pair(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DownloadDefaultKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key pair if a default key pair does not currently exist in the Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.download_default_key_pair(
    XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadDefaultKeyPairErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.download_default_key_pair(
    XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadDefaultKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDownloadDefaultKeyPairOrStr](amazon_lightsail/models/enums/x_amz_target_download_default_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DownloadDefaultKeyPairErrorBody](amazon_lightsail/errors/download_default_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DownloadDefaultKeyPairErrorBody](amazon_lightsail/errors/download_default_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_key_pair(x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific key pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.get_key_pair(XAmzTargetGetKeyPair.LIGHTSAIL_20161128_GET_KEY_PAIR)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPairErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.get_key_pair(
    XAmzTargetGetKeyPair.LIGHTSAIL_20161128_GET_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKeyPairOrStr](amazon_lightsail/models/enums/x_amz_target_get_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetKeyPairErrorBody](amazon_lightsail/errors/get_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyPairErrorBody](amazon_lightsail/errors/get_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_key_pairs(x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyPairsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all key pairs in the user's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.get_key_pairs(XAmzTargetGetKeyPairs.LIGHTSAIL_20161128_GET_KEY_PAIRS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPairsErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.get_key_pairs(
    XAmzTargetGetKeyPairs.LIGHTSAIL_20161128_GET_KEY_PAIRS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPairsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKeyPairsOrStr](amazon_lightsail/models/enums/x_amz_target_get_key_pairs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetKeyPairsErrorBody](amazon_lightsail/errors/get_key_pairs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyPairsErrorBody](amazon_lightsail/errors/get_key_pairs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_key_pair(x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a public SSH key from a specific key pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keypairs.with_raw_response.import_key_pair(XAmzTargetImportKeyPair.LIGHTSAIL_20161128_IMPORT_KEY_PAIR)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportKeyPairErrorBody
```

**Async**

```python
result = await async_client.keypairs.with_raw_response.import_key_pair(
    XAmzTargetImportKeyPair.LIGHTSAIL_20161128_IMPORT_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportKeyPairOrStr](amazon_lightsail/models/enums/x_amz_target_import_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [ImportKeyPairErrorBody](amazon_lightsail/errors/import_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportKeyPairErrorBody](amazon_lightsail/errors/import_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoadBalancers

> Source: [LoadBalancers](amazon_lightsail/apis/load_balancers.py)

<details>
<summary><code>def attach_instances_to_load_balancer2(x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachInstancesToLoadBalancer2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to the load balancer and the health check status is available. The attach instances to load balancer operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.attach_instances_to_load_balancer2(
    XAmzTargetAttachInstancesToLoadBalancer.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesToLoadBalancer2ErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.attach_instances_to_load_balancer2(
    XAmzTargetAttachInstancesToLoadBalancer.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesToLoadBalancer2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAttachInstancesToLoadBalancerOrStr](amazon_lightsail/models/enums/x_amz_target_attach_instances_to_load_balancer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachInstancesToLoadBalancer2ErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachInstancesToLoadBalancer2ErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_load_balancer(x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see Configure your Lightsail instances for load balancing. You can create up to 10 load balancers per AWS Region in your account. When you create a load balancer, you can specify a unique name and port settings. To change additional load balancer settings, use the UpdateLoadBalancerAttribute operation. The create load balancer operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.create_load_balancer(
    XAmzTargetAmazonLightsailLoadBalancersApi.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.create_load_balancer(
    XAmzTargetAmazonLightsailLoadBalancersApi.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailLoadBalancersApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_load_balancers_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateLoadBalancerErrorBody](amazon_lightsail/errors/create_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoadBalancerErrorBody](amazon_lightsail/errors/create_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_load_balancer(x_amz_target: XAmzTargetDeleteLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership again. The delete load balancer operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.delete_load_balancer(
    XAmzTargetDeleteLoadBalancer.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.delete_load_balancer(
    XAmzTargetDeleteLoadBalancer.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLoadBalancerOrStr](amazon_lightsail/models/enums/x_amz_target_delete_load_balancer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteLoadBalancerErrorBody](amazon_lightsail/errors/delete_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoadBalancerErrorBody](amazon_lightsail/errors/delete_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_instances_from_load_balancer2(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachInstancesFromLoadBalancer2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are no longer needed before they are detached from the load balancer. The detach instances from load balancer operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.detach_instances_from_load_balancer2(
    XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesFromLoadBalancer2ErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.detach_instances_from_load_balancer2(
    XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesFromLoadBalancer2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachInstancesFromLoadBalancerOrStr](amazon_lightsail/models/enums/x_amz_target_detach_instances_from_load_balancer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachInstancesFromLoadBalancer2ErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachInstancesFromLoadBalancer2ErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_load_balancer(x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified Lightsail load balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.get_load_balancer(
    XAmzTargetGetLoadBalancer.LIGHTSAIL_20161128_GET_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.get_load_balancer(
    XAmzTargetGetLoadBalancer.LIGHTSAIL_20161128_GET_LOAD_BALANCER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoadBalancerOrStr](amazon_lightsail/models/enums/x_amz_target_get_load_balancer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetLoadBalancerErrorBody](amazon_lightsail/errors/get_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoadBalancerErrorBody](amazon_lightsail/errors/get_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_load_balancer_metric_data(x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoadBalancerMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about health metrics for your Lightsail load balancer. Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.get_load_balancer_metric_data(
    XAmzTargetGetLoadBalancerMetricData.LIGHTSAIL_20161128_GET_LOAD_BALANCER_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerMetricDataErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.get_load_balancer_metric_data(
    XAmzTargetGetLoadBalancerMetricData.LIGHTSAIL_20161128_GET_LOAD_BALANCER_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoadBalancerMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_load_balancer_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetLoadBalancerMetricDataErrorBody](amazon_lightsail/errors/get_load_balancer_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoadBalancerMetricDataErrorBody](amazon_lightsail/errors/get_load_balancer_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_load_balancer_tls_policies(x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoadBalancerTlsPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of TLS security policies that you can apply to Lightsail load balancers. For more information about load balancer TLS security policies, see Configuring TLS security policies on your Amazon Lightsail load balancers in the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.get_load_balancer_tls_policies(
    XAmzTargetGetLoadBalancerTlsPolicies.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerTlsPoliciesErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.get_load_balancer_tls_policies(
    XAmzTargetGetLoadBalancerTlsPolicies.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancerTlsPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoadBalancerTlsPoliciesOrStr](amazon_lightsail/models/enums/x_amz_target_get_load_balancer_tls_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetLoadBalancerTlsPoliciesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoadBalancerTlsPoliciesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_load_balancers(x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoadBalancersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all load balancers in an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.get_load_balancers(
    XAmzTargetGetLoadBalancers.LIGHTSAIL_20161128_GET_LOAD_BALANCERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancersErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.get_load_balancers(
    XAmzTargetGetLoadBalancers.LIGHTSAIL_20161128_GET_LOAD_BALANCERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoadBalancersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoadBalancersOrStr](amazon_lightsail/models/enums/x_amz_target_get_load_balancers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetLoadBalancersErrorBody](amazon_lightsail/errors/get_load_balancers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoadBalancersErrorBody](amazon_lightsail/errors/get_load_balancers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_load_balancer_attribute(x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLoadBalancerAttributeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified attribute for a load balancer. You can only update one attribute at a time. The update load balancer attribute operation supports tag-based access control via resource tags applied to the resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.update_load_balancer_attribute(
    XAmzTargetUpdateLoadBalancerAttribute.LIGHTSAIL_20161128_UPDATE_LOAD_BALANCER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoadBalancerAttributeErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.update_load_balancer_attribute(
    XAmzTargetUpdateLoadBalancerAttribute.LIGHTSAIL_20161128_UPDATE_LOAD_BALANCER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoadBalancerAttributeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLoadBalancerAttributeOrStr](amazon_lightsail/models/enums/x_amz_target_update_load_balancer_attribute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateLoadBalancerAttributeErrorBody](amazon_lightsail/errors/update_load_balancer_attribute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLoadBalancerAttributeErrorBody](amazon_lightsail/errors/update_load_balancer_attribute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_lightsail/apis/operations.py)

<details>
<summary><code>def allocate_static_ip(x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateStaticIpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allocates a static IP address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_static_ip(
    XAmzTargetAmazonLightsailOperationsApi.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateStaticIpErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_static_ip(
    XAmzTargetAmazonLightsailOperationsApi.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateStaticIpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailOperationsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AllocateStaticIpErrorBody](amazon_lightsail/errors/allocate_static_ip_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateStaticIpErrorBody](amazon_lightsail/errors/allocate_static_ip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def close_instance_public_ports2(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CloseInstancePublicPorts2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based access control via resource tags applied to the resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.close_instance_public_ports2(
    XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloseInstancePublicPorts2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.close_instance_public_ports2(
    XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CloseInstancePublicPorts2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCloseInstancePublicPortsOrStr](amazon_lightsail/models/enums/x_amz_target_close_instance_public_ports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CloseInstancePublicPorts2ErrorBody](amazon_lightsail/errors/close_instance_public_ports2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CloseInstancePublicPorts2ErrorBody](amazon_lightsail/errors/close_instance_public_ports2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_snapshot(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopySnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name parameters. When copying an automatic snapshot, be sure to define the source region, source resource name, target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_snapshot(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_snapshot(
    XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCopySnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_copy_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CopySnapshotErrorBody](amazon_lightsail/errors/copy_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopySnapshotErrorBody](amazon_lightsail/errors/copy_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def download_default_key_pair2(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DownloadDefaultKeyPair2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key pair if a default key pair does not currently exist in the Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.download_default_key_pair2(
    XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadDefaultKeyPair2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.download_default_key_pair2(
    XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadDefaultKeyPair2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDownloadDefaultKeyPairOrStr](amazon_lightsail/models/enums/x_amz_target_download_default_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DownloadDefaultKeyPair2ErrorBody](amazon_lightsail/errors/download_default_key_pair2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DownloadDefaultKeyPair2ErrorBody](amazon_lightsail/errors/download_default_key_pair2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_operation(x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific operation. Operations include events such as when you create an instance, allocate a static IP, attach a static IP, and so on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_operation(XAmzTargetGetOperation.LIGHTSAIL_20161128_GET_OPERATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_operation(
    XAmzTargetGetOperation.LIGHTSAIL_20161128_GET_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOperationOrStr](amazon_lightsail/models/enums/x_amz_target_get_operation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetOperationErrorBody](amazon_lightsail/errors/get_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOperationErrorBody](amazon_lightsail/errors/get_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_operations(x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all operations. Results are returned from oldest to newest, up to a maximum of 200. Results can be paged by making each subsequent call to GetOperations use the maximum (last) statusChangedAt value from the previous request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_operations(XAmzTargetGetOperations.LIGHTSAIL_20161128_GET_OPERATIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_operations(
    XAmzTargetGetOperations.LIGHTSAIL_20161128_GET_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOperationsOrStr](amazon_lightsail/models/enums/x_amz_target_get_operations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetOperationsErrorBody](amazon_lightsail/errors/get_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOperationsErrorBody](amazon_lightsail/errors/get_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_operations_for_resource(x_amz_target: XAmzTargetGetOperationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOperationsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets operations for a specific resource (an instance or a static IP).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_operations_for_resource(
    XAmzTargetGetOperationsForResource.LIGHTSAIL_20161128_GET_OPERATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_operations_for_resource(
    XAmzTargetGetOperationsForResource.LIGHTSAIL_20161128_GET_OPERATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOperationsForResourceOrStr](amazon_lightsail/models/enums/x_amz_target_get_operations_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetOperationsForResourceErrorBody](amazon_lightsail/errors/get_operations_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOperationsForResourceErrorBody](amazon_lightsail/errors/get_operations_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def is_vpc_peered2(x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IsVpcPeered2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a Boolean value indicating whether your Lightsail VPC is peered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.is_vpc_peered2(XAmzTargetIsVpcPeered.LIGHTSAIL_20161128_IS_VPC_PEERED)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IsVpcPeered2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.is_vpc_peered2(
    XAmzTargetIsVpcPeered.LIGHTSAIL_20161128_IS_VPC_PEERED
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IsVpcPeered2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetIsVpcPeeredOrStr](amazon_lightsail/models/enums/x_amz_target_is_vpc_peered.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [IsVpcPeered2ErrorBody](amazon_lightsail/errors/is_vpc_peered2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IsVpcPeered2ErrorBody](amazon_lightsail/errors/is_vpc_peered2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def open_instance_public_ports2(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, OpenInstancePublicPorts2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access control via resource tags applied to the resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.open_instance_public_ports2(
    XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenInstancePublicPorts2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.open_instance_public_ports2(
    XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenInstancePublicPorts2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOpenInstancePublicPortsOrStr](amazon_lightsail/models/enums/x_amz_target_open_instance_public_ports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [OpenInstancePublicPorts2ErrorBody](amazon_lightsail/errors/open_instance_public_ports2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[OpenInstancePublicPorts2ErrorBody](amazon_lightsail/errors/open_instance_public_ports2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def peer_vpc2(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PeerVpc2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Peers the Lightsail VPC with the user's default VPC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.peer_vpc2(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PeerVpc2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.peer_vpc2(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PeerVpc2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPeerVpcOrStr](amazon_lightsail/models/enums/x_amz_target_peer_vpc.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [PeerVpc2ErrorBody](amazon_lightsail/errors/peer_vpc2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PeerVpc2ErrorBody](amazon_lightsail/errors/peer_vpc2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_instance2(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootInstance2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts a specific instance. The reboot instance operation supports tag-based access control via resource tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_instance2(
    XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootInstance2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_instance2(
    XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootInstance2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootInstanceOrStr](amazon_lightsail/models/enums/x_amz_target_reboot_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [RebootInstance2ErrorBody](amazon_lightsail/errors/reboot_instance2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootInstance2ErrorBody](amazon_lightsail/errors/reboot_instance2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_relational_database(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_relational_database(
    XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_relational_database(
    XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_reboot_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [RebootRelationalDatabaseErrorBody](amazon_lightsail/errors/reboot_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootRelationalDatabaseErrorBody](amazon_lightsail/errors/reboot_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def release_static_ip(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReleaseStaticIpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific static IP from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.release_static_ip(
    XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReleaseStaticIpErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.release_static_ip(
    XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReleaseStaticIpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReleaseStaticIpOrStr](amazon_lightsail/models/enums/x_amz_target_release_static_ip.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [ReleaseStaticIpErrorBody](amazon_lightsail/errors/release_static_ip_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReleaseStaticIpErrorBody](amazon_lightsail/errors/release_static_ip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unpeer_vpc2(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnpeerVpc2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unpeers the Lightsail VPC from the user's default VPC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unpeer_vpc2(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpeerVpc2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unpeer_vpc2(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnpeerVpc2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnpeerVpcOrStr](amazon_lightsail/models/enums/x_amz_target_unpeer_vpc.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UnpeerVpc2ErrorBody](amazon_lightsail/errors/unpeer_vpc2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnpeerVpc2ErrorBody](amazon_lightsail/errors/unpeer_vpc2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Regions

> Source: [Regions](amazon_lightsail/apis/regions.py)

<details>
<summary><code>def get_regions(x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRegionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all valid regions for Amazon Lightsail. Use the include availability zones parameter to also return the Availability Zones in a region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.regions.with_raw_response.get_regions(
    XAmzTargetAmazonLightsailRegionsApi.LIGHTSAIL_20161128_GET_REGIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegionsErrorBody
```

**Async**

```python
result = await async_client.regions.with_raw_response.get_regions(
    XAmzTargetAmazonLightsailRegionsApi.LIGHTSAIL_20161128_GET_REGIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailRegionsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_regions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRegionsErrorBody](amazon_lightsail/errors/get_regions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRegionsErrorBody](amazon_lightsail/errors/get_regions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RelationalDatabases

> Source: [RelationalDatabases](amazon_lightsail/apis/relational_databases.py)

<details>
<summary><code>def create_relational_database(x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new database in Amazon Lightsail. The create relational database operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.create_relational_database(
    XAmzTargetAmazonLightsailRelationalDatabasesApi.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.create_relational_database(
    XAmzTargetAmazonLightsailRelationalDatabasesApi.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_relational_databases_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateRelationalDatabaseErrorBody](amazon_lightsail/errors/create_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRelationalDatabaseErrorBody](amazon_lightsail/errors/create_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_relational_database_from_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRelationalDatabaseFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new database from an existing database snapshot in Amazon Lightsail. You can create a new database from a snapshot in if something goes wrong with your original database, or to change it to a different plan, such as a high availability or standard plan. The create relational database from snapshot operation supports tag-based access control via request tags and resource tags applied to the resource identified by relationalDatabaseSnapshotName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.create_relational_database_from_snapshot(
    XAmzTargetCreateRelationalDatabaseFromSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.create_relational_database_from_snapshot(
    XAmzTargetCreateRelationalDatabaseFromSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_relational_database_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateRelationalDatabaseFromSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_from_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRelationalDatabaseFromSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_relational_database_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRelationalDatabaseSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of a database, and to save data before deleting a database. The create relational database snapshot operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.create_relational_database_snapshot(
    XAmzTargetCreateRelationalDatabaseSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.create_relational_database_snapshot(
    XAmzTargetCreateRelationalDatabaseSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRelationalDatabaseSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRelationalDatabaseSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_relational_database_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_relational_database(x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a database in Amazon Lightsail. The delete relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.delete_relational_database(
    XAmzTargetDeleteRelationalDatabase.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.delete_relational_database(
    XAmzTargetDeleteRelationalDatabase.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_delete_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteRelationalDatabaseErrorBody](amazon_lightsail/errors/delete_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRelationalDatabaseErrorBody](amazon_lightsail/errors/delete_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_relational_database_snapshot(x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRelationalDatabaseSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a database snapshot in Amazon Lightsail. The delete relational database snapshot operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.delete_relational_database_snapshot(
    XAmzTargetDeleteRelationalDatabaseSnapshot.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.delete_relational_database_snapshot(
    XAmzTargetDeleteRelationalDatabaseSnapshot.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRelationalDatabaseSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRelationalDatabaseSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_delete_relational_database_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/delete_relational_database_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/delete_relational_database_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database(x_amz_target: XAmzTargetGetRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific database in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database(
    XAmzTargetGetRelationalDatabase.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database(
    XAmzTargetGetRelationalDatabase.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseErrorBody](amazon_lightsail/errors/get_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseErrorBody](amazon_lightsail/errors/get_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_blueprints(x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseBlueprintsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine version of a database. You can use a blueprint ID to create a new database that runs a specific database engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_blueprints(
    XAmzTargetGetRelationalDatabaseBlueprints.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BLUEPRINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseBlueprintsErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_blueprints(
    XAmzTargetGetRelationalDatabaseBlueprints.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BLUEPRINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseBlueprintsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseBlueprintsOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_blueprints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseBlueprintsErrorBody](amazon_lightsail/errors/get_relational_database_blueprints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseBlueprintsErrorBody](amazon_lightsail/errors/get_relational_database_blueprints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_bundles(x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseBundlesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance specifications for a database. You can use a bundle ID to create a new database with explicit performance specifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_bundles(
    XAmzTargetGetRelationalDatabaseBundles.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseBundlesErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_bundles(
    XAmzTargetGetRelationalDatabaseBundles.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BUNDLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseBundlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseBundlesOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_bundles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseBundlesErrorBody](amazon_lightsail/errors/get_relational_database_bundles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseBundlesErrorBody](amazon_lightsail/errors/get_relational_database_bundles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_events(x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of events for a specific database in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_events(
    XAmzTargetGetRelationalDatabaseEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseEventsErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_events(
    XAmzTargetGetRelationalDatabaseEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseEventsOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseEventsErrorBody](amazon_lightsail/errors/get_relational_database_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseEventsErrorBody](amazon_lightsail/errors/get_relational_database_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_log_events(x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseLogEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of log events for a database in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_log_events(
    XAmzTargetGetRelationalDatabaseLogEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseLogEventsErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_log_events(
    XAmzTargetGetRelationalDatabaseLogEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseLogEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseLogEventsOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_log_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseLogEventsErrorBody](amazon_lightsail/errors/get_relational_database_log_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseLogEventsErrorBody](amazon_lightsail/errors/get_relational_database_log_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_log_streams(x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseLogStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of available log streams for a specific database in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_log_streams(
    XAmzTargetGetRelationalDatabaseLogStreams.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseLogStreamsErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_log_streams(
    XAmzTargetGetRelationalDatabaseLogStreams.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseLogStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseLogStreamsOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_log_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseLogStreamsErrorBody](amazon_lightsail/errors/get_relational_database_log_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseLogStreamsErrorBody](amazon_lightsail/errors/get_relational_database_log_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_master_user_password(x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseMasterUserPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current, previous, or pending versions of the master user password for a Lightsail database. The GetRelationalDatabaseMasterUserPassword operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_master_user_password(
    XAmzTargetGetRelationalDatabaseMasterUserPassword.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_MASTER_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseMasterUserPasswordErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_master_user_password(
    XAmzTargetGetRelationalDatabaseMasterUserPassword.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_MASTER_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseMasterUserPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_master_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseMasterUserPasswordErrorBody](amazon_lightsail/errors/get_relational_database_master_user_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseMasterUserPasswordErrorBody](amazon_lightsail/errors/get_relational_database_master_user_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_metric_data(x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the data points of the specified metric for a database in Amazon Lightsail. Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_metric_data(
    XAmzTargetGetRelationalDatabaseMetricData.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseMetricDataErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_metric_data(
    XAmzTargetGetRelationalDatabaseMetricData.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseMetricDataOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseMetricDataErrorBody](amazon_lightsail/errors/get_relational_database_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseMetricDataErrorBody](amazon_lightsail/errors/get_relational_database_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_parameters(x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all of the runtime parameters offered by the underlying database software, or engine, for a specific database in Amazon Lightsail. In addition to the parameter names and values, this operation returns other information about each parameter. This information includes whether changes require a reboot, whether the parameter is modifiable, the allowed values, and the data types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_parameters(
    XAmzTargetGetRelationalDatabaseParameters.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseParametersErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_parameters(
    XAmzTargetGetRelationalDatabaseParameters.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseParametersOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_parameters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/get_relational_database_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/get_relational_database_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_snapshot(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific database snapshot in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_snapshot(
    XAmzTargetGetRelationalDatabaseSnapshot.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_snapshot(
    XAmzTargetGetRelationalDatabaseSnapshot.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/get_relational_database_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/get_relational_database_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_database_snapshots(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabaseSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all of your database snapshots in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_database_snapshots(
    XAmzTargetGetRelationalDatabaseSnapshots.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseSnapshotsErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_database_snapshots(
    XAmzTargetGetRelationalDatabaseSnapshots.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabaseSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabaseSnapshotsOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_database_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabaseSnapshotsErrorBody](amazon_lightsail/errors/get_relational_database_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabaseSnapshotsErrorBody](amazon_lightsail/errors/get_relational_database_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_relational_databases(x_amz_target: XAmzTargetGetRelationalDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRelationalDatabasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all of your databases in Amazon Lightsail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.get_relational_databases(
    XAmzTargetGetRelationalDatabases.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabasesErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.get_relational_databases(
    XAmzTargetGetRelationalDatabases.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRelationalDatabasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRelationalDatabasesOrStr](amazon_lightsail/models/enums/x_amz_target_get_relational_databases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetRelationalDatabasesErrorBody](amazon_lightsail/errors/get_relational_databases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRelationalDatabasesErrorBody](amazon_lightsail/errors/get_relational_databases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_relational_database2(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootRelationalDatabase2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.reboot_relational_database2(
    XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootRelationalDatabase2ErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.reboot_relational_database2(
    XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootRelationalDatabase2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_reboot_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [RebootRelationalDatabase2ErrorBody](amazon_lightsail/errors/reboot_relational_database2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootRelationalDatabase2ErrorBody](amazon_lightsail/errors/reboot_relational_database2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_relational_database(x_amz_target: XAmzTargetStartRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a specific database from a stopped state in Amazon Lightsail. To restart a database, use the reboot relational database operation. The start relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.start_relational_database(
    XAmzTargetStartRelationalDatabase.LIGHTSAIL_20161128_START_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.start_relational_database(
    XAmzTargetStartRelationalDatabase.LIGHTSAIL_20161128_START_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_start_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StartRelationalDatabaseErrorBody](amazon_lightsail/errors/start_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartRelationalDatabaseErrorBody](amazon_lightsail/errors/start_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_relational_database(x_amz_target: XAmzTargetStopRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a specific database that is currently running in Amazon Lightsail. If you don't manually start your database instance after it has been stopped for seven consecutive days, Amazon Lightsail automatically starts it for you. This action helps ensure that your database instance doesn't fall behind on any required maintenance updates. The stop relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.stop_relational_database(
    XAmzTargetStopRelationalDatabase.LIGHTSAIL_20161128_STOP_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.stop_relational_database(
    XAmzTargetStopRelationalDatabase.LIGHTSAIL_20161128_STOP_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_stop_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [StopRelationalDatabaseErrorBody](amazon_lightsail/errors/stop_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopRelationalDatabaseErrorBody](amazon_lightsail/errors/stop_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_relational_database(x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRelationalDatabaseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the update of one or more attributes of a database in Amazon Lightsail. Updates are applied immediately, or in cases where the updates could result in an outage, are applied during the database's predefined maintenance window. The update relational database operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.update_relational_database(
    XAmzTargetUpdateRelationalDatabase.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRelationalDatabaseErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.update_relational_database(
    XAmzTargetUpdateRelationalDatabase.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRelationalDatabaseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRelationalDatabaseOrStr](amazon_lightsail/models/enums/x_amz_target_update_relational_database.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateRelationalDatabaseErrorBody](amazon_lightsail/errors/update_relational_database_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRelationalDatabaseErrorBody](amazon_lightsail/errors/update_relational_database_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_relational_database_parameters(x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRelationalDatabaseParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the update of one or more parameters of a database in Amazon Lightsail. Parameter updates don't cause outages; therefore, their application is not subject to the preferred maintenance window. However, there are two ways in which parameter updates are applied: dynamic or pending-reboot. Parameters marked with a dynamic apply type are applied immediately. Parameters marked with a pending-reboot apply type are applied only after the database is rebooted using the reboot relational database operation. The update relational database parameters operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.relational_databases.with_raw_response.update_relational_database_parameters(
    XAmzTargetUpdateRelationalDatabaseParameters.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRelationalDatabaseParametersErrorBody
```

**Async**

```python
result = await async_client.relational_databases.with_raw_response.update_relational_database_parameters(
    XAmzTargetUpdateRelationalDatabaseParameters.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRelationalDatabaseParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRelationalDatabaseParametersOrStr](amazon_lightsail/models/enums/x_amz_target_update_relational_database_parameters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UpdateRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/update_relational_database_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/update_relational_database_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Setup

> Source: [Setup](amazon_lightsail/apis/setup.py)

<details>
<summary><code>def get_setup_history(x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSetupHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information for five of the most recent SetupInstanceHttps requests that were ran on the target instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.setup.with_raw_response.get_setup_history(
    XAmzTargetAmazonLightsailSetupApi.LIGHTSAIL_20161128_GET_SETUP_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSetupHistoryErrorBody
```

**Async**

```python
result = await async_client.setup.with_raw_response.get_setup_history(
    XAmzTargetAmazonLightsailSetupApi.LIGHTSAIL_20161128_GET_SETUP_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSetupHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailSetupApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_setup_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetSetupHistoryErrorBody](amazon_lightsail/errors/get_setup_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSetupHistoryErrorBody](amazon_lightsail/errors/get_setup_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Snapshots

> Source: [Snapshots](amazon_lightsail/apis/snapshots.py)

<details>
<summary><code>def copy_snapshot2(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopySnapshot2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail. When copying a manual snapshot, be sure to define the source region, source snapshot name, and target snapshot name parameters. When copying an automatic snapshot, be sure to define the source region, source resource name, target snapshot name, and either the restore date or the use latest restorable auto snapshot parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.copy_snapshot2(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshot2ErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.copy_snapshot2(
    XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopySnapshot2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCopySnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_copy_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CopySnapshot2ErrorBody](amazon_lightsail/errors/copy_snapshot2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopySnapshot2ErrorBody](amazon_lightsail/errors/copy_snapshot2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_disk_from_snapshot(x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDiskFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be attached to an Amazon Lightsail instance in the same Availability Zone (us-east-2a). The create disk from snapshot operation supports tag-based access control via request tags and resource tags applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.create_disk_from_snapshot(
    XAmzTargetCreateDiskFromSnapshot.LIGHTSAIL_20161128_CREATE_DISK_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.create_disk_from_snapshot(
    XAmzTargetCreateDiskFromSnapshot.LIGHTSAIL_20161128_CREATE_DISK_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDiskFromSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_disk_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDiskFromSnapshotErrorBody](amazon_lightsail/errors/create_disk_from_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDiskFromSnapshotErrorBody](amazon_lightsail/errors/create_disk_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_disk_snapshot(x_amz_target: XAmzTargetCreateDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDiskSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and to save data before shutting down a Lightsail instance. You can take a snapshot of an attached disk that is in use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is issued. This may exclude any data that has been cached by any applications or the operating system. If you can pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete. Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and complete snapshot. You may remount and use your disk while the snapshot status is pending. You can also use this operation to create a snapshot of an instance's system volume. You might want to do this, for example, to recover data from the system volume of a botched instance or to create a backup of the system volume like you would for a block storage disk. To create a snapshot of a system volume, just define the instance name para

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.create_disk_snapshot(
    XAmzTargetCreateDiskSnapshot.LIGHTSAIL_20161128_CREATE_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.create_disk_snapshot(
    XAmzTargetCreateDiskSnapshot.LIGHTSAIL_20161128_CREATE_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDiskSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDiskSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_disk_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateDiskSnapshotErrorBody](amazon_lightsail/errors/create_disk_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDiskSnapshotErrorBody](amazon_lightsail/errors/create_disk_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instance_snapshot(x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstanceSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new instance that is based on that snapshot. The create instance snapshot operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.create_instance_snapshot(
    XAmzTargetCreateInstanceSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.create_instance_snapshot(
    XAmzTargetCreateInstanceSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstanceSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_instance_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateInstanceSnapshotErrorBody](amazon_lightsail/errors/create_instance_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstanceSnapshotErrorBody](amazon_lightsail/errors/create_instance_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instances_from_snapshot2(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstancesFromSnapshot2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances from snapshot operation supports tag-based access control via request tags and resource tags applied to the resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.create_instances_from_snapshot2(
    XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesFromSnapshot2ErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.create_instances_from_snapshot2(
    XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstancesFromSnapshot2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstancesFromSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_create_instances_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [CreateInstancesFromSnapshot2ErrorBody](amazon_lightsail/errors/create_instances_from_snapshot2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstancesFromSnapshot2ErrorBody](amazon_lightsail/errors/create_instances_from_snapshot2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_auto_snapshot(x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAutoSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an automatic snapshot of an instance or disk. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.delete_auto_snapshot(
    XAmzTargetDeleteAutoSnapshot.LIGHTSAIL_20161128_DELETE_AUTO_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutoSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.delete_auto_snapshot(
    XAmzTargetDeleteAutoSnapshot.LIGHTSAIL_20161128_DELETE_AUTO_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutoSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAutoSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_delete_auto_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteAutoSnapshotErrorBody](amazon_lightsail/errors/delete_auto_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAutoSnapshotErrorBody](amazon_lightsail/errors/delete_auto_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_disk_snapshot(x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDiskSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified disk snapshot. When you make periodic snapshots of a disk, the snapshots are incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior snapshots have been deleted, all active snapshots will have access to all the information needed to restore the disk. The delete disk snapshot operation supports tag-based access control via resource tags applied to the resource identified by disk snapshot name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.delete_disk_snapshot(
    XAmzTargetDeleteDiskSnapshot.LIGHTSAIL_20161128_DELETE_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiskSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.delete_disk_snapshot(
    XAmzTargetDeleteDiskSnapshot.LIGHTSAIL_20161128_DELETE_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDiskSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDiskSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_delete_disk_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteDiskSnapshotErrorBody](amazon_lightsail/errors/delete_disk_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDiskSnapshotErrorBody](amazon_lightsail/errors/delete_disk_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance_snapshot(x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInstanceSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific snapshot of a virtual private server (or instance). The delete instance snapshot operation supports tag-based access control via resource tags applied to the resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.delete_instance_snapshot(
    XAmzTargetDeleteInstanceSnapshot.LIGHTSAIL_20161128_DELETE_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.delete_instance_snapshot(
    XAmzTargetDeleteInstanceSnapshot.LIGHTSAIL_20161128_DELETE_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_delete_instance_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DeleteInstanceSnapshotErrorBody](amazon_lightsail/errors/delete_instance_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInstanceSnapshotErrorBody](amazon_lightsail/errors/delete_instance_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_snapshot(x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon EC2). This operation results in an export snapshot record that can be used with the create cloud formation stack operation to create new Amazon EC2 instances. Exported instance snapshots appear in Amazon EC2 as Amazon Machine Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume. Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon Web Services Region in Amazon EC2 as the source Lightsail snapshot. The export snapshot operation supports tag-based access control via resource tags applied to the resource identified by source snapshot name. For more information, see the Amazon Lightsail Developer Guide. Use the get instance snapshots or get disk snapshots operations to get a list of snapshots that you can export to Amazon EC2.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.export_snapshot(
    XAmzTargetAmazonLightsailSnapshotsApi.LIGHTSAIL_20161128_EXPORT_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.export_snapshot(
    XAmzTargetAmazonLightsailSnapshotsApi.LIGHTSAIL_20161128_EXPORT_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailSnapshotsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_snapshots_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [ExportSnapshotErrorBody](amazon_lightsail/errors/export_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportSnapshotErrorBody](amazon_lightsail/errors/export_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_auto_snapshots(x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAutoSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the available automatic snapshots for an instance or disk. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_auto_snapshots(
    XAmzTargetGetAutoSnapshots.LIGHTSAIL_20161128_GET_AUTO_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutoSnapshotsErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_auto_snapshots(
    XAmzTargetGetAutoSnapshots.LIGHTSAIL_20161128_GET_AUTO_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutoSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAutoSnapshotsOrStr](amazon_lightsail/models/enums/x_amz_target_get_auto_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetAutoSnapshotsErrorBody](amazon_lightsail/errors/get_auto_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAutoSnapshotsErrorBody](amazon_lightsail/errors/get_auto_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_disk_snapshot(x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDiskSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific block storage disk snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_disk_snapshot(
    XAmzTargetGetDiskSnapshot.LIGHTSAIL_20161128_GET_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_disk_snapshot(
    XAmzTargetGetDiskSnapshot.LIGHTSAIL_20161128_GET_DISK_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDiskSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_get_disk_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDiskSnapshotErrorBody](amazon_lightsail/errors/get_disk_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDiskSnapshotErrorBody](amazon_lightsail/errors/get_disk_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_disk_snapshots(x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDiskSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all block storage disk snapshots in your AWS account and region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_disk_snapshots(
    XAmzTargetGetDiskSnapshots.LIGHTSAIL_20161128_GET_DISK_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskSnapshotsErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_disk_snapshots(
    XAmzTargetGetDiskSnapshots.LIGHTSAIL_20161128_GET_DISK_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiskSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDiskSnapshotsOrStr](amazon_lightsail/models/enums/x_amz_target_get_disk_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetDiskSnapshotsErrorBody](amazon_lightsail/errors/get_disk_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDiskSnapshotsErrorBody](amazon_lightsail/errors/get_disk_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_export_snapshot_records(x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetExportSnapshotRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all export snapshot records created as a result of the export snapshot operation. An export snapshot record can be used to create a new Amazon EC2 instance and its related resources with the CreateCloudFormationStack action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_export_snapshot_records(
    XAmzTargetGetExportSnapshotRecords.LIGHTSAIL_20161128_GET_EXPORT_SNAPSHOT_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportSnapshotRecordsErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_export_snapshot_records(
    XAmzTargetGetExportSnapshotRecords.LIGHTSAIL_20161128_GET_EXPORT_SNAPSHOT_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportSnapshotRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetExportSnapshotRecordsOrStr](amazon_lightsail/models/enums/x_amz_target_get_export_snapshot_records.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetExportSnapshotRecordsErrorBody](amazon_lightsail/errors/get_export_snapshot_records_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetExportSnapshotRecordsErrorBody](amazon_lightsail/errors/get_export_snapshot_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_snapshot(x_amz_target: XAmzTargetGetInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific instance snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_instance_snapshot(
    XAmzTargetGetInstanceSnapshot.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceSnapshotErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_instance_snapshot(
    XAmzTargetGetInstanceSnapshot.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceSnapshotOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceSnapshotErrorBody](amazon_lightsail/errors/get_instance_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceSnapshotErrorBody](amazon_lightsail/errors/get_instance_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_snapshots(x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all instance snapshots for the user's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.snapshots.with_raw_response.get_instance_snapshots(
    XAmzTargetGetInstanceSnapshots.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceSnapshotsErrorBody
```

**Async**

```python
result = await async_client.snapshots.with_raw_response.get_instance_snapshots(
    XAmzTargetGetInstanceSnapshots.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceSnapshotsOrStr](amazon_lightsail/models/enums/x_amz_target_get_instance_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetInstanceSnapshotsErrorBody](amazon_lightsail/errors/get_instance_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceSnapshotsErrorBody](amazon_lightsail/errors/get_instance_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StaticIps

> Source: [StaticIps](amazon_lightsail/apis/static_ips.py)

<details>
<summary><code>def allocate_static_ip2(x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateStaticIp2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allocates a static IP address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.allocate_static_ip2(
    XAmzTargetAllocateStaticIp.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateStaticIp2ErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.allocate_static_ip2(
    XAmzTargetAllocateStaticIp.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateStaticIp2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateStaticIpOrStr](amazon_lightsail/models/enums/x_amz_target_allocate_static_ip.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AllocateStaticIp2ErrorBody](amazon_lightsail/errors/allocate_static_ip2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateStaticIp2ErrorBody](amazon_lightsail/errors/allocate_static_ip2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_static_ip(x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachStaticIpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a static IP address to a specific Amazon Lightsail instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.attach_static_ip(
    XAmzTargetAmazonLightsailStaticIpsApi.LIGHTSAIL_20161128_ATTACH_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachStaticIpErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.attach_static_ip(
    XAmzTargetAmazonLightsailStaticIpsApi.LIGHTSAIL_20161128_ATTACH_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachStaticIpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailStaticIpsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_static_ips_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [AttachStaticIpErrorBody](amazon_lightsail/errors/attach_static_ip_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachStaticIpErrorBody](amazon_lightsail/errors/attach_static_ip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_static_ip(x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachStaticIpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches a static IP from the Amazon Lightsail instance to which it is attached.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.detach_static_ip(
    XAmzTargetDetachStaticIp.LIGHTSAIL_20161128_DETACH_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachStaticIpErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.detach_static_ip(
    XAmzTargetDetachStaticIp.LIGHTSAIL_20161128_DETACH_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachStaticIpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachStaticIpOrStr](amazon_lightsail/models/enums/x_amz_target_detach_static_ip.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [DetachStaticIpErrorBody](amazon_lightsail/errors/detach_static_ip_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachStaticIpErrorBody](amazon_lightsail/errors/detach_static_ip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_static_ip(x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetStaticIpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an Amazon Lightsail static IP.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.get_static_ip(XAmzTargetGetStaticIp.LIGHTSAIL_20161128_GET_STATIC_IP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticIpErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.get_static_ip(
    XAmzTargetGetStaticIp.LIGHTSAIL_20161128_GET_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticIpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStaticIpOrStr](amazon_lightsail/models/enums/x_amz_target_get_static_ip.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetStaticIpErrorBody](amazon_lightsail/errors/get_static_ip_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetStaticIpErrorBody](amazon_lightsail/errors/get_static_ip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_static_ips(x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetStaticIpsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all static IPs in the user's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.get_static_ips(XAmzTargetGetStaticIps.LIGHTSAIL_20161128_GET_STATIC_IPS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticIpsErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.get_static_ips(
    XAmzTargetGetStaticIps.LIGHTSAIL_20161128_GET_STATIC_IPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticIpsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStaticIpsOrStr](amazon_lightsail/models/enums/x_amz_target_get_static_ips.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [GetStaticIpsErrorBody](amazon_lightsail/errors/get_static_ips_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetStaticIpsErrorBody](amazon_lightsail/errors/get_static_ips_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def release_static_ip2(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReleaseStaticIp2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific static IP from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.static_ips.with_raw_response.release_static_ip2(
    XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReleaseStaticIp2ErrorBody
```

**Async**

```python
result = await async_client.static_ips.with_raw_response.release_static_ip2(
    XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReleaseStaticIp2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReleaseStaticIpOrStr](amazon_lightsail/models/enums/x_amz_target_release_static_ip.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [ReleaseStaticIp2ErrorBody](amazon_lightsail/errors/release_static_ip2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReleaseStaticIp2ErrorBody](amazon_lightsail/errors/release_static_ip2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_lightsail/apis/tags.py)

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetAmazonLightsailTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to the specified Amazon Lightsail resource. Each resource can have a maximum of 50 tags. Each tag consists of a key and an optional value. Tag keys must be unique per resource. For more information about tags, see the Amazon Lightsail Developer Guide. The tag resource operation supports tag-based access control via request tags and resource tags applied to the resource identified by resource name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource(XAmzTargetAmazonLightsailTagsApi.LIGHTSAIL_20161128_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource(
    XAmzTargetAmazonLightsailTagsApi.LIGHTSAIL_20161128_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonLightsailTagsApiOrStr](amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [TagResourceErrorBody](amazon_lightsail/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_lightsail/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified set of tag keys and their values from the specified Amazon Lightsail resource. The untag resource operation supports tag-based access control via request tags and resource tags applied to the resource identified by resource name. For more information, see the Amazon Lightsail Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource(XAmzTargetUntagResource.LIGHTSAIL_20161128_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource(
    XAmzTargetUntagResource.LIGHTSAIL_20161128_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_lightsail/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_lightsail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_lightsail/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_lightsail/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_lightsail/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 428, 500 | <code>[RawError](amazon_lightsail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_lightsail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

