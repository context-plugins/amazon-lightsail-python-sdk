# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonLightsailClient](amazon_lightsail/client.py)

## Account

> Source: [Account](amazon_lightsail/apis/account.py)

<details>
<summary><code>def create_cloud_formation_stack(x_amz_target: XAmzTargetCreateCloudFormationStackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.create_cloud_formation_stack(
        XAmzTargetCreateCloudFormationStack.LIGHTSAIL_20161128_CREATE_CLOUD_FORMATION_STACK
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCloudFormationStackErrorBody
```

**Async**

```python
try:
    await async_client.account.create_cloud_formation_stack(
        XAmzTargetCreateCloudFormationStack.LIGHTSAIL_20161128_CREATE_CLOUD_FORMATION_STACK
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCloudFormationStackErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateCloudFormationStackErrorBody](amazon_lightsail/errors/create_cloud_formation_stack_error.py)&#93;</code>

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
<summary><code>def create_gui_session_access_details(x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.create_gui_session_access_details(
        XAmzTargetCreateGuiSessionAccessDetails.LIGHTSAIL_20161128_CREATE_GUI_SESSION_ACCESS_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGuiSessionAccessDetailsErrorBody
```

**Async**

```python
try:
    await async_client.account.create_gui_session_access_details(
        XAmzTargetCreateGuiSessionAccessDetails.LIGHTSAIL_20161128_CREATE_GUI_SESSION_ACCESS_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGuiSessionAccessDetailsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateGuiSessionAccessDetailsErrorBody](amazon_lightsail/errors/create_gui_session_access_details_error.py)&#93;</code>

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
<summary><code>def delete_known_host_keys(x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.delete_known_host_keys(XAmzTargetDeleteKnownHostKeys.LIGHTSAIL_20161128_DELETE_KNOWN_HOST_KEYS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteKnownHostKeysErrorBody
```

**Async**

```python
try:
    await async_client.account.delete_known_host_keys(
        XAmzTargetDeleteKnownHostKeys.LIGHTSAIL_20161128_DELETE_KNOWN_HOST_KEYS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteKnownHostKeysErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteKnownHostKeysErrorBody](amazon_lightsail/errors/delete_known_host_keys_error.py)&#93;</code>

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
<summary><code>def disable_add_on(x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.disable_add_on(XAmzTargetDisableAddOn.LIGHTSAIL_20161128_DISABLE_ADD_ON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableAddOnErrorBody
```

**Async**

```python
try:
    await async_client.account.disable_add_on(XAmzTargetDisableAddOn.LIGHTSAIL_20161128_DISABLE_ADD_ON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableAddOnErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DisableAddOnErrorBody](amazon_lightsail/errors/disable_add_on_error.py)&#93;</code>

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
<summary><code>def enable_add_on(x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.enable_add_on(XAmzTargetEnableAddOn.LIGHTSAIL_20161128_ENABLE_ADD_ON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableAddOnErrorBody
```

**Async**

```python
try:
    await async_client.account.enable_add_on(XAmzTargetEnableAddOn.LIGHTSAIL_20161128_ENABLE_ADD_ON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableAddOnErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[EnableAddOnErrorBody](amazon_lightsail/errors/enable_add_on_error.py)&#93;</code>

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
<summary><code>def get_active_names(x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.get_active_names(XAmzTargetGetActiveNames.LIGHTSAIL_20161128_GET_ACTIVE_NAMES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActiveNamesErrorBody
```

**Async**

```python
try:
    await async_client.account.get_active_names(XAmzTargetGetActiveNames.LIGHTSAIL_20161128_GET_ACTIVE_NAMES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActiveNamesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetActiveNamesErrorBody](amazon_lightsail/errors/get_active_names_error.py)&#93;</code>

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
<summary><code>def get_cloud_formation_stack_records(x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.get_cloud_formation_stack_records(
        XAmzTargetGetCloudFormationStackRecords.LIGHTSAIL_20161128_GET_CLOUD_FORMATION_STACK_RECORDS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCloudFormationStackRecordsErrorBody
```

**Async**

```python
try:
    await async_client.account.get_cloud_formation_stack_records(
        XAmzTargetGetCloudFormationStackRecords.LIGHTSAIL_20161128_GET_CLOUD_FORMATION_STACK_RECORDS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCloudFormationStackRecordsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetCloudFormationStackRecordsErrorBody](amazon_lightsail/errors/get_cloud_formation_stack_records_error.py)&#93;</code>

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
<summary><code>def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.get_profile(XAmzTargetGetProfile.LIGHTSAIL_20161128_GET_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProfileErrorBody
```

**Async**

```python
try:
    await async_client.account.get_profile(XAmzTargetGetProfile.LIGHTSAIL_20161128_GET_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetProfileErrorBody](amazon_lightsail/errors/get_profile_error.py)&#93;</code>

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
<summary><code>def is_vpc_peered(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.is_vpc_peered(XAmzTarget.LIGHTSAIL_20161128_IS_VPC_PEERED)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsVpcPeeredErrorBody
```

**Async**

```python
try:
    await async_client.account.is_vpc_peered(XAmzTarget.LIGHTSAIL_20161128_IS_VPC_PEERED)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsVpcPeeredErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[IsVpcPeeredErrorBody](amazon_lightsail/errors/is_vpc_peered_error.py)&#93;</code>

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
<summary><code>def peer_vpc(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.peer_vpc(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PeerVpcErrorBody
```

**Async**

```python
try:
    await async_client.account.peer_vpc(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PeerVpcErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[PeerVpcErrorBody](amazon_lightsail/errors/peer_vpc_error.py)&#93;</code>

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
<summary><code>def set_ip_address_type(x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.set_ip_address_type(XAmzTargetSetIpAddressType.LIGHTSAIL_20161128_SET_IP_ADDRESS_TYPE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetIpAddressTypeErrorBody
```

**Async**

```python
try:
    await async_client.account.set_ip_address_type(XAmzTargetSetIpAddressType.LIGHTSAIL_20161128_SET_IP_ADDRESS_TYPE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetIpAddressTypeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[SetIpAddressTypeErrorBody](amazon_lightsail/errors/set_ip_address_type_error.py)&#93;</code>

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
<summary><code>def start_gui_session(x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.start_gui_session(XAmzTargetStartGuiSession.LIGHTSAIL_20161128_START_GUI_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartGuiSessionErrorBody
```

**Async**

```python
try:
    await async_client.account.start_gui_session(XAmzTargetStartGuiSession.LIGHTSAIL_20161128_START_GUI_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartGuiSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StartGuiSessionErrorBody](amazon_lightsail/errors/start_gui_session_error.py)&#93;</code>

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
<summary><code>def stop_gui_session(x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.stop_gui_session(XAmzTargetStopGuiSession.LIGHTSAIL_20161128_STOP_GUI_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopGuiSessionErrorBody
```

**Async**

```python
try:
    await async_client.account.stop_gui_session(XAmzTargetStopGuiSession.LIGHTSAIL_20161128_STOP_GUI_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopGuiSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StopGuiSessionErrorBody](amazon_lightsail/errors/stop_gui_session_error.py)&#93;</code>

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
<summary><code>def unpeer_vpc(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.account.unpeer_vpc(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpeerVpcErrorBody
```

**Async**

```python
try:
    await async_client.account.unpeer_vpc(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpeerVpcErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UnpeerVpcErrorBody](amazon_lightsail/errors/unpeer_vpc_error.py)&#93;</code>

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
<summary><code>def delete_alarm(x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.alarms.delete_alarm(XAmzTargetAmazonLightsailAlarmsApi.LIGHTSAIL_20161128_DELETE_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAlarmErrorBody
```

**Async**

```python
try:
    await async_client.alarms.delete_alarm(XAmzTargetAmazonLightsailAlarmsApi.LIGHTSAIL_20161128_DELETE_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAlarmErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteAlarmErrorBody](amazon_lightsail/errors/delete_alarm_error.py)&#93;</code>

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
<summary><code>def get_alarms(x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.alarms.get_alarms(XAmzTargetGetAlarms.LIGHTSAIL_20161128_GET_ALARMS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAlarmsErrorBody
```

**Async**

```python
try:
    await async_client.alarms.get_alarms(XAmzTargetGetAlarms.LIGHTSAIL_20161128_GET_ALARMS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAlarmsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetAlarmsErrorBody](amazon_lightsail/errors/get_alarms_error.py)&#93;</code>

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
<summary><code>def put_alarm(x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.alarms.put_alarm(XAmzTargetPutAlarm.LIGHTSAIL_20161128_PUT_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAlarmErrorBody
```

**Async**

```python
try:
    await async_client.alarms.put_alarm(XAmzTargetPutAlarm.LIGHTSAIL_20161128_PUT_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAlarmErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[PutAlarmErrorBody](amazon_lightsail/errors/put_alarm_error.py)&#93;</code>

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
<summary><code>def test_alarm(x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.alarms.test_alarm(XAmzTargetTestAlarm.LIGHTSAIL_20161128_TEST_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestAlarmErrorBody
```

**Async**

```python
try:
    await async_client.alarms.test_alarm(XAmzTargetTestAlarm.LIGHTSAIL_20161128_TEST_ALARM)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestAlarmErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[TestAlarmErrorBody](amazon_lightsail/errors/test_alarm_error.py)&#93;</code>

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
<summary><code>def attach_disk(x_amz_target: XAmzTargetAmazonLightsailBlockstorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.attach_disk(XAmzTargetAmazonLightsailBlockstorageApi.LIGHTSAIL_20161128_ATTACH_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachDiskErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.attach_disk(XAmzTargetAmazonLightsailBlockstorageApi.LIGHTSAIL_20161128_ATTACH_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachDiskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachDiskErrorBody](amazon_lightsail/errors/attach_disk_error.py)&#93;</code>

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
<summary><code>def create_disk(x_amz_target: XAmzTargetCreateDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.create_disk(XAmzTargetCreateDisk.LIGHTSAIL_20161128_CREATE_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.create_disk(XAmzTargetCreateDisk.LIGHTSAIL_20161128_CREATE_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDiskErrorBody](amazon_lightsail/errors/create_disk_error.py)&#93;</code>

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
<summary><code>def delete_disk(x_amz_target: XAmzTargetDeleteDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.delete_disk(XAmzTargetDeleteDisk.LIGHTSAIL_20161128_DELETE_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiskErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.delete_disk(XAmzTargetDeleteDisk.LIGHTSAIL_20161128_DELETE_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteDiskErrorBody](amazon_lightsail/errors/delete_disk_error.py)&#93;</code>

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
<summary><code>def detach_disk(x_amz_target: XAmzTargetDetachDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.detach_disk(XAmzTargetDetachDisk.LIGHTSAIL_20161128_DETACH_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachDiskErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.detach_disk(XAmzTargetDetachDisk.LIGHTSAIL_20161128_DETACH_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachDiskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachDiskErrorBody](amazon_lightsail/errors/detach_disk_error.py)&#93;</code>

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
<summary><code>def get_disk(x_amz_target: XAmzTargetGetDiskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.get_disk(XAmzTargetGetDisk.LIGHTSAIL_20161128_GET_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.get_disk(XAmzTargetGetDisk.LIGHTSAIL_20161128_GET_DISK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDiskErrorBody](amazon_lightsail/errors/get_disk_error.py)&#93;</code>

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
<summary><code>def get_disks(x_amz_target: XAmzTargetGetDisksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blockstorage.get_disks(XAmzTargetGetDisks.LIGHTSAIL_20161128_GET_DISKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDisksErrorBody
```

**Async**

```python
try:
    await async_client.blockstorage.get_disks(XAmzTargetGetDisks.LIGHTSAIL_20161128_GET_DISKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDisksErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDisksErrorBody](amazon_lightsail/errors/get_disks_error.py)&#93;</code>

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
<summary><code>def get_blueprints(x_amz_target: XAmzTargetAmazonLightsailBlueprintsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.blueprints.get_blueprints(XAmzTargetAmazonLightsailBlueprintsApi.LIGHTSAIL_20161128_GET_BLUEPRINTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlueprintsErrorBody
```

**Async**

```python
try:
    await async_client.blueprints.get_blueprints(
        XAmzTargetAmazonLightsailBlueprintsApi.LIGHTSAIL_20161128_GET_BLUEPRINTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlueprintsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBlueprintsErrorBody](amazon_lightsail/errors/get_blueprints_error.py)&#93;</code>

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
<summary><code>def create_bucket(x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.create_bucket(XAmzTargetAmazonLightsailBucketsApi.LIGHTSAIL_20161128_CREATE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBucketErrorBody
```

**Async**

```python
try:
    await async_client.buckets.create_bucket(XAmzTargetAmazonLightsailBucketsApi.LIGHTSAIL_20161128_CREATE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBucketErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateBucketErrorBody](amazon_lightsail/errors/create_bucket_error.py)&#93;</code>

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
<summary><code>def create_bucket_access_key(x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.create_bucket_access_key(XAmzTargetCreateBucketAccessKey.LIGHTSAIL_20161128_CREATE_BUCKET_ACCESS_KEY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBucketAccessKeyErrorBody
```

**Async**

```python
try:
    await async_client.buckets.create_bucket_access_key(
        XAmzTargetCreateBucketAccessKey.LIGHTSAIL_20161128_CREATE_BUCKET_ACCESS_KEY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBucketAccessKeyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateBucketAccessKeyErrorBody](amazon_lightsail/errors/create_bucket_access_key_error.py)&#93;</code>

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
<summary><code>def delete_bucket(x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.delete_bucket(XAmzTargetDeleteBucket.LIGHTSAIL_20161128_DELETE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBucketErrorBody
```

**Async**

```python
try:
    await async_client.buckets.delete_bucket(XAmzTargetDeleteBucket.LIGHTSAIL_20161128_DELETE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBucketErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteBucketErrorBody](amazon_lightsail/errors/delete_bucket_error.py)&#93;</code>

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
<summary><code>def delete_bucket_access_key(x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.delete_bucket_access_key(XAmzTargetDeleteBucketAccessKey.LIGHTSAIL_20161128_DELETE_BUCKET_ACCESS_KEY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBucketAccessKeyErrorBody
```

**Async**

```python
try:
    await async_client.buckets.delete_bucket_access_key(
        XAmzTargetDeleteBucketAccessKey.LIGHTSAIL_20161128_DELETE_BUCKET_ACCESS_KEY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBucketAccessKeyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteBucketAccessKeyErrorBody](amazon_lightsail/errors/delete_bucket_access_key_error.py)&#93;</code>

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
<summary><code>def get_bucket_access_keys(x_amz_target: XAmzTargetGetBucketAccessKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.get_bucket_access_keys(XAmzTargetGetBucketAccessKeys.LIGHTSAIL_20161128_GET_BUCKET_ACCESS_KEYS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketAccessKeysErrorBody
```

**Async**

```python
try:
    await async_client.buckets.get_bucket_access_keys(
        XAmzTargetGetBucketAccessKeys.LIGHTSAIL_20161128_GET_BUCKET_ACCESS_KEYS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketAccessKeysErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBucketAccessKeysErrorBody](amazon_lightsail/errors/get_bucket_access_keys_error.py)&#93;</code>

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
<summary><code>def get_bucket_bundles(x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.get_bucket_bundles(XAmzTargetGetBucketBundles.LIGHTSAIL_20161128_GET_BUCKET_BUNDLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketBundlesErrorBody
```

**Async**

```python
try:
    await async_client.buckets.get_bucket_bundles(XAmzTargetGetBucketBundles.LIGHTSAIL_20161128_GET_BUCKET_BUNDLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketBundlesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBucketBundlesErrorBody](amazon_lightsail/errors/get_bucket_bundles_error.py)&#93;</code>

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
<summary><code>def get_bucket_metric_data(x_amz_target: XAmzTargetGetBucketMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.get_bucket_metric_data(XAmzTargetGetBucketMetricData.LIGHTSAIL_20161128_GET_BUCKET_METRIC_DATA)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.buckets.get_bucket_metric_data(
        XAmzTargetGetBucketMetricData.LIGHTSAIL_20161128_GET_BUCKET_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBucketMetricDataErrorBody](amazon_lightsail/errors/get_bucket_metric_data_error.py)&#93;</code>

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
<summary><code>def get_buckets(x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.get_buckets(XAmzTargetGetBuckets.LIGHTSAIL_20161128_GET_BUCKETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketsErrorBody
```

**Async**

```python
try:
    await async_client.buckets.get_buckets(XAmzTargetGetBuckets.LIGHTSAIL_20161128_GET_BUCKETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBucketsErrorBody](amazon_lightsail/errors/get_buckets_error.py)&#93;</code>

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
<summary><code>def set_resource_access_for_bucket(x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.set_resource_access_for_bucket(
        XAmzTargetSetResourceAccessForBucket.LIGHTSAIL_20161128_SET_RESOURCE_ACCESS_FOR_BUCKET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetResourceAccessForBucketErrorBody
```

**Async**

```python
try:
    await async_client.buckets.set_resource_access_for_bucket(
        XAmzTargetSetResourceAccessForBucket.LIGHTSAIL_20161128_SET_RESOURCE_ACCESS_FOR_BUCKET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetResourceAccessForBucketErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[SetResourceAccessForBucketErrorBody](amazon_lightsail/errors/set_resource_access_for_bucket_error.py)&#93;</code>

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
<summary><code>def update_bucket(x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.update_bucket(XAmzTargetUpdateBucket.LIGHTSAIL_20161128_UPDATE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBucketErrorBody
```

**Async**

```python
try:
    await async_client.buckets.update_bucket(XAmzTargetUpdateBucket.LIGHTSAIL_20161128_UPDATE_BUCKET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBucketErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateBucketErrorBody](amazon_lightsail/errors/update_bucket_error.py)&#93;</code>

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
<summary><code>def update_bucket_bundle(x_amz_target: XAmzTargetUpdateBucketBundleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.buckets.update_bucket_bundle(XAmzTargetUpdateBucketBundle.LIGHTSAIL_20161128_UPDATE_BUCKET_BUNDLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBucketBundleErrorBody
```

**Async**

```python
try:
    await async_client.buckets.update_bucket_bundle(
        XAmzTargetUpdateBucketBundle.LIGHTSAIL_20161128_UPDATE_BUCKET_BUNDLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBucketBundleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateBucketBundleErrorBody](amazon_lightsail/errors/update_bucket_bundle_error.py)&#93;</code>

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
<summary><code>def get_bundles(x_amz_target: XAmzTargetAmazonLightsailBundlesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.bundles.get_bundles(XAmzTargetAmazonLightsailBundlesApi.LIGHTSAIL_20161128_GET_BUNDLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBundlesErrorBody
```

**Async**

```python
try:
    await async_client.bundles.get_bundles(XAmzTargetAmazonLightsailBundlesApi.LIGHTSAIL_20161128_GET_BUNDLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBundlesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetBundlesErrorBody](amazon_lightsail/errors/get_bundles_error.py)&#93;</code>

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
<summary><code>def attach_certificate_to_distribution(x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.attach_certificate_to_distribution(
        XAmzTargetAmazonLightsailCertificatesApi.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCertificateToDistributionErrorBody
```

**Async**

```python
try:
    await async_client.certificates.attach_certificate_to_distribution(
        XAmzTargetAmazonLightsailCertificatesApi.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCertificateToDistributionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachCertificateToDistributionErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution_error.py)&#93;</code>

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
<summary><code>def attach_load_balancer_tls_certificate(x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.attach_load_balancer_tls_certificate(
        XAmzTargetAttachLoadBalancerTlsCertificate.LIGHTSAIL_20161128_ATTACH_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
try:
    await async_client.certificates.attach_load_balancer_tls_certificate(
        XAmzTargetAttachLoadBalancerTlsCertificate.LIGHTSAIL_20161128_ATTACH_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachLoadBalancerTlsCertificateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/attach_load_balancer_tls_certificate_error.py)&#93;</code>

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
<summary><code>def create_certificate(x_amz_target: XAmzTargetCreateCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.create_certificate(XAmzTargetCreateCertificate.LIGHTSAIL_20161128_CREATE_CERTIFICATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCertificateErrorBody
```

**Async**

```python
try:
    await async_client.certificates.create_certificate(
        XAmzTargetCreateCertificate.LIGHTSAIL_20161128_CREATE_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCertificateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateCertificateErrorBody](amazon_lightsail/errors/create_certificate_error.py)&#93;</code>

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
<summary><code>def create_load_balancer_tls_certificate(x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.create_load_balancer_tls_certificate(
        XAmzTargetCreateLoadBalancerTlsCertificate.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
try:
    await async_client.certificates.create_load_balancer_tls_certificate(
        XAmzTargetCreateLoadBalancerTlsCertificate.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoadBalancerTlsCertificateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/create_load_balancer_tls_certificate_error.py)&#93;</code>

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
<summary><code>def delete_certificate(x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.delete_certificate(XAmzTargetDeleteCertificate.LIGHTSAIL_20161128_DELETE_CERTIFICATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCertificateErrorBody
```

**Async**

```python
try:
    await async_client.certificates.delete_certificate(
        XAmzTargetDeleteCertificate.LIGHTSAIL_20161128_DELETE_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCertificateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteCertificateErrorBody](amazon_lightsail/errors/delete_certificate_error.py)&#93;</code>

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
<summary><code>def delete_load_balancer_tls_certificate(x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.delete_load_balancer_tls_certificate(
        XAmzTargetDeleteLoadBalancerTlsCertificate.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoadBalancerTlsCertificateErrorBody
```

**Async**

```python
try:
    await async_client.certificates.delete_load_balancer_tls_certificate(
        XAmzTargetDeleteLoadBalancerTlsCertificate.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER_TLS_CERTIFICATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoadBalancerTlsCertificateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteLoadBalancerTlsCertificateErrorBody](amazon_lightsail/errors/delete_load_balancer_tls_certificate_error.py)&#93;</code>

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
<summary><code>def detach_certificate_from_distribution(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.detach_certificate_from_distribution(
        XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCertificateFromDistributionErrorBody
```

**Async**

```python
try:
    await async_client.certificates.detach_certificate_from_distribution(
        XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCertificateFromDistributionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachCertificateFromDistributionErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution_error.py)&#93;</code>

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
<summary><code>def get_certificates(x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.get_certificates(XAmzTargetGetCertificates.LIGHTSAIL_20161128_GET_CERTIFICATES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCertificatesErrorBody
```

**Async**

```python
try:
    await async_client.certificates.get_certificates(XAmzTargetGetCertificates.LIGHTSAIL_20161128_GET_CERTIFICATES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCertificatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetCertificatesErrorBody](amazon_lightsail/errors/get_certificates_error.py)&#93;</code>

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
<summary><code>def get_load_balancer_tls_certificates(x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.certificates.get_load_balancer_tls_certificates(
        XAmzTargetGetLoadBalancerTlsCertificates.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_CERTIFICATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerTlsCertificatesErrorBody
```

**Async**

```python
try:
    await async_client.certificates.get_load_balancer_tls_certificates(
        XAmzTargetGetLoadBalancerTlsCertificates.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_CERTIFICATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerTlsCertificatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetLoadBalancerTlsCertificatesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_certificates_error.py)&#93;</code>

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
<summary><code>def create_contact_method(x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.contact_methods.create_contact_method(
        XAmzTargetAmazonLightsailContactMethodsApi.LIGHTSAIL_20161128_CREATE_CONTACT_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactMethodErrorBody
```

**Async**

```python
try:
    await async_client.contact_methods.create_contact_method(
        XAmzTargetAmazonLightsailContactMethodsApi.LIGHTSAIL_20161128_CREATE_CONTACT_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactMethodErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateContactMethodErrorBody](amazon_lightsail/errors/create_contact_method_error.py)&#93;</code>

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
<summary><code>def delete_contact_method(x_amz_target: XAmzTargetDeleteContactMethodOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.contact_methods.delete_contact_method(XAmzTargetDeleteContactMethod.LIGHTSAIL_20161128_DELETE_CONTACT_METHOD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactMethodErrorBody
```

**Async**

```python
try:
    await async_client.contact_methods.delete_contact_method(
        XAmzTargetDeleteContactMethod.LIGHTSAIL_20161128_DELETE_CONTACT_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactMethodErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteContactMethodErrorBody](amazon_lightsail/errors/delete_contact_method_error.py)&#93;</code>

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
<summary><code>def get_contact_methods(x_amz_target: XAmzTargetGetContactMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.contact_methods.get_contact_methods(XAmzTargetGetContactMethods.LIGHTSAIL_20161128_GET_CONTACT_METHODS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactMethodsErrorBody
```

**Async**

```python
try:
    await async_client.contact_methods.get_contact_methods(
        XAmzTargetGetContactMethods.LIGHTSAIL_20161128_GET_CONTACT_METHODS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactMethodsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContactMethodsErrorBody](amazon_lightsail/errors/get_contact_methods_error.py)&#93;</code>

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
<summary><code>def send_contact_method_verification(x_amz_target: XAmzTargetSendContactMethodVerificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.contact_methods.send_contact_method_verification(
        XAmzTargetSendContactMethodVerification.LIGHTSAIL_20161128_SEND_CONTACT_METHOD_VERIFICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendContactMethodVerificationErrorBody
```

**Async**

```python
try:
    await async_client.contact_methods.send_contact_method_verification(
        XAmzTargetSendContactMethodVerification.LIGHTSAIL_20161128_SEND_CONTACT_METHOD_VERIFICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendContactMethodVerificationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[SendContactMethodVerificationErrorBody](amazon_lightsail/errors/send_contact_method_verification_error.py)&#93;</code>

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
<summary><code>def create_container_service(x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.create_container_service(
        XAmzTargetAmazonLightsailContainerServicesApi.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceErrorBody
```

**Async**

```python
try:
    await async_client.container_services.create_container_service(
        XAmzTargetAmazonLightsailContainerServicesApi.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateContainerServiceErrorBody](amazon_lightsail/errors/create_container_service_error.py)&#93;</code>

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
<summary><code>def create_container_service_deployment(x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.create_container_service_deployment(
        XAmzTargetCreateContainerServiceDeployment.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_DEPLOYMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceDeploymentErrorBody
```

**Async**

```python
try:
    await async_client.container_services.create_container_service_deployment(
        XAmzTargetCreateContainerServiceDeployment.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_DEPLOYMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceDeploymentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateContainerServiceDeploymentErrorBody](amazon_lightsail/errors/create_container_service_deployment_error.py)&#93;</code>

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
<summary><code>def create_container_service_registry_login(x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.create_container_service_registry_login(
        XAmzTargetCreateContainerServiceRegistryLogin.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_REGISTRY_LOGIN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceRegistryLoginErrorBody
```

**Async**

```python
try:
    await async_client.container_services.create_container_service_registry_login(
        XAmzTargetCreateContainerServiceRegistryLogin.LIGHTSAIL_20161128_CREATE_CONTAINER_SERVICE_REGISTRY_LOGIN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerServiceRegistryLoginErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateContainerServiceRegistryLoginErrorBody](amazon_lightsail/errors/create_container_service_registry_login_error.py)&#93;</code>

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
<summary><code>def delete_container_image(x_amz_target: XAmzTargetDeleteContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.delete_container_image(
        XAmzTargetDeleteContainerImage.LIGHTSAIL_20161128_DELETE_CONTAINER_IMAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerImageErrorBody
```

**Async**

```python
try:
    await async_client.container_services.delete_container_image(
        XAmzTargetDeleteContainerImage.LIGHTSAIL_20161128_DELETE_CONTAINER_IMAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerImageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteContainerImageErrorBody](amazon_lightsail/errors/delete_container_image_error.py)&#93;</code>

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
<summary><code>def delete_container_service(x_amz_target: XAmzTargetDeleteContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.delete_container_service(
        XAmzTargetDeleteContainerService.LIGHTSAIL_20161128_DELETE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerServiceErrorBody
```

**Async**

```python
try:
    await async_client.container_services.delete_container_service(
        XAmzTargetDeleteContainerService.LIGHTSAIL_20161128_DELETE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerServiceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteContainerServiceErrorBody](amazon_lightsail/errors/delete_container_service_error.py)&#93;</code>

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
<summary><code>def get_container_api_metadata(x_amz_target: XAmzTargetGetContainerApiMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_api_metadata(
        XAmzTargetGetContainerApiMetadata.LIGHTSAIL_20161128_GET_CONTAINER_API_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerApiMetadataErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_api_metadata(
        XAmzTargetGetContainerApiMetadata.LIGHTSAIL_20161128_GET_CONTAINER_API_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerApiMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerApiMetadataErrorBody](amazon_lightsail/errors/get_container_api_metadata_error.py)&#93;</code>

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
<summary><code>def get_container_images(x_amz_target: XAmzTargetGetContainerImagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_images(XAmzTargetGetContainerImages.LIGHTSAIL_20161128_GET_CONTAINER_IMAGES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerImagesErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_images(
        XAmzTargetGetContainerImages.LIGHTSAIL_20161128_GET_CONTAINER_IMAGES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerImagesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerImagesErrorBody](amazon_lightsail/errors/get_container_images_error.py)&#93;</code>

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
<summary><code>def get_container_log(x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_log(XAmzTargetGetContainerLog.LIGHTSAIL_20161128_GET_CONTAINER_LOG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerLogErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_log(
        XAmzTargetGetContainerLog.LIGHTSAIL_20161128_GET_CONTAINER_LOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerLogErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerLogErrorBody](amazon_lightsail/errors/get_container_log_error.py)&#93;</code>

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
<summary><code>def get_container_service_deployments(x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_service_deployments(
        XAmzTargetGetContainerServiceDeployments.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_DEPLOYMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServiceDeploymentsErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_service_deployments(
        XAmzTargetGetContainerServiceDeployments.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_DEPLOYMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServiceDeploymentsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerServiceDeploymentsErrorBody](amazon_lightsail/errors/get_container_service_deployments_error.py)&#93;</code>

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
<summary><code>def get_container_service_metric_data(x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_service_metric_data(
        XAmzTargetGetContainerServiceMetricData.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServiceMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_service_metric_data(
        XAmzTargetGetContainerServiceMetricData.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServiceMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerServiceMetricDataErrorBody](amazon_lightsail/errors/get_container_service_metric_data_error.py)&#93;</code>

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
<summary><code>def get_container_service_powers(x_amz_target: XAmzTargetGetContainerServicePowersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_service_powers(
        XAmzTargetGetContainerServicePowers.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_POWERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServicePowersErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_service_powers(
        XAmzTargetGetContainerServicePowers.LIGHTSAIL_20161128_GET_CONTAINER_SERVICE_POWERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServicePowersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerServicePowersErrorBody](amazon_lightsail/errors/get_container_service_powers_error.py)&#93;</code>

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
<summary><code>def get_container_services(x_amz_target: XAmzTargetGetContainerServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.get_container_services(
        XAmzTargetGetContainerServices.LIGHTSAIL_20161128_GET_CONTAINER_SERVICES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServicesErrorBody
```

**Async**

```python
try:
    await async_client.container_services.get_container_services(
        XAmzTargetGetContainerServices.LIGHTSAIL_20161128_GET_CONTAINER_SERVICES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerServicesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetContainerServicesErrorBody](amazon_lightsail/errors/get_container_services_error.py)&#93;</code>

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
<summary><code>def register_container_image(x_amz_target: XAmzTargetRegisterContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.register_container_image(
        XAmzTargetRegisterContainerImage.LIGHTSAIL_20161128_REGISTER_CONTAINER_IMAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterContainerImageErrorBody
```

**Async**

```python
try:
    await async_client.container_services.register_container_image(
        XAmzTargetRegisterContainerImage.LIGHTSAIL_20161128_REGISTER_CONTAINER_IMAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterContainerImageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[RegisterContainerImageErrorBody](amazon_lightsail/errors/register_container_image_error.py)&#93;</code>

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
<summary><code>def update_container_service(x_amz_target: XAmzTargetUpdateContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.container_services.update_container_service(
        XAmzTargetUpdateContainerService.LIGHTSAIL_20161128_UPDATE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContainerServiceErrorBody
```

**Async**

```python
try:
    await async_client.container_services.update_container_service(
        XAmzTargetUpdateContainerService.LIGHTSAIL_20161128_UPDATE_CONTAINER_SERVICE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContainerServiceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateContainerServiceErrorBody](amazon_lightsail/errors/update_container_service_error.py)&#93;</code>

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
<summary><code>def get_cost_estimate(x_amz_target: XAmzTargetAmazonLightsailCostEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.cost_estimate_api.get_cost_estimate(
        XAmzTargetAmazonLightsailCostEstimateApi.LIGHTSAIL_20161128_GET_COST_ESTIMATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCostEstimateErrorBody
```

**Async**

```python
try:
    await async_client.cost_estimate_api.get_cost_estimate(
        XAmzTargetAmazonLightsailCostEstimateApi.LIGHTSAIL_20161128_GET_COST_ESTIMATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCostEstimateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetCostEstimateErrorBody](amazon_lightsail/errors/get_cost_estimate_error.py)&#93;</code>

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
<summary><code>def attach_certificate_to_distribution2(x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.attach_certificate_to_distribution2(
        XAmzTargetAttachCertificateToDistribution.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCertificateToDistribution2ErrorBody
```

**Async**

```python
try:
    await async_client.distributions.attach_certificate_to_distribution2(
        XAmzTargetAttachCertificateToDistribution.LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCertificateToDistribution2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachCertificateToDistribution2ErrorBody](amazon_lightsail/errors/attach_certificate_to_distribution2_error.py)&#93;</code>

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
<summary><code>def create_distribution(x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.create_distribution(
        XAmzTargetAmazonLightsailDistributionsApi.LIGHTSAIL_20161128_CREATE_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDistributionErrorBody
```

**Async**

```python
try:
    await async_client.distributions.create_distribution(
        XAmzTargetAmazonLightsailDistributionsApi.LIGHTSAIL_20161128_CREATE_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDistributionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDistributionErrorBody](amazon_lightsail/errors/create_distribution_error.py)&#93;</code>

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
<summary><code>def delete_distribution(x_amz_target: XAmzTargetDeleteDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.delete_distribution(XAmzTargetDeleteDistribution.LIGHTSAIL_20161128_DELETE_DISTRIBUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDistributionErrorBody
```

**Async**

```python
try:
    await async_client.distributions.delete_distribution(
        XAmzTargetDeleteDistribution.LIGHTSAIL_20161128_DELETE_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDistributionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteDistributionErrorBody](amazon_lightsail/errors/delete_distribution_error.py)&#93;</code>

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
<summary><code>def detach_certificate_from_distribution2(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.detach_certificate_from_distribution2(
        XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCertificateFromDistribution2ErrorBody
```

**Async**

```python
try:
    await async_client.distributions.detach_certificate_from_distribution2(
        XAmzTargetDetachCertificateFromDistribution.LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCertificateFromDistribution2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachCertificateFromDistribution2ErrorBody](amazon_lightsail/errors/detach_certificate_from_distribution2_error.py)&#93;</code>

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
<summary><code>def get_distribution_bundles(x_amz_target: XAmzTargetGetDistributionBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.get_distribution_bundles(
        XAmzTargetGetDistributionBundles.LIGHTSAIL_20161128_GET_DISTRIBUTION_BUNDLES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionBundlesErrorBody
```

**Async**

```python
try:
    await async_client.distributions.get_distribution_bundles(
        XAmzTargetGetDistributionBundles.LIGHTSAIL_20161128_GET_DISTRIBUTION_BUNDLES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionBundlesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDistributionBundlesErrorBody](amazon_lightsail/errors/get_distribution_bundles_error.py)&#93;</code>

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
<summary><code>def get_distribution_latest_cache_reset(x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.get_distribution_latest_cache_reset(
        XAmzTargetGetDistributionLatestCacheReset.LIGHTSAIL_20161128_GET_DISTRIBUTION_LATEST_CACHE_RESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionLatestCacheResetErrorBody
```

**Async**

```python
try:
    await async_client.distributions.get_distribution_latest_cache_reset(
        XAmzTargetGetDistributionLatestCacheReset.LIGHTSAIL_20161128_GET_DISTRIBUTION_LATEST_CACHE_RESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionLatestCacheResetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDistributionLatestCacheResetErrorBody](amazon_lightsail/errors/get_distribution_latest_cache_reset_error.py)&#93;</code>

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
<summary><code>def get_distribution_metric_data(x_amz_target: XAmzTargetGetDistributionMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.get_distribution_metric_data(
        XAmzTargetGetDistributionMetricData.LIGHTSAIL_20161128_GET_DISTRIBUTION_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.distributions.get_distribution_metric_data(
        XAmzTargetGetDistributionMetricData.LIGHTSAIL_20161128_GET_DISTRIBUTION_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDistributionMetricDataErrorBody](amazon_lightsail/errors/get_distribution_metric_data_error.py)&#93;</code>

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
<summary><code>def get_distributions(x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.get_distributions(XAmzTargetGetDistributions.LIGHTSAIL_20161128_GET_DISTRIBUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionsErrorBody
```

**Async**

```python
try:
    await async_client.distributions.get_distributions(XAmzTargetGetDistributions.LIGHTSAIL_20161128_GET_DISTRIBUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDistributionsErrorBody](amazon_lightsail/errors/get_distributions_error.py)&#93;</code>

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
<summary><code>def reset_distribution_cache(x_amz_target: XAmzTargetResetDistributionCacheOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.reset_distribution_cache(
        XAmzTargetResetDistributionCache.LIGHTSAIL_20161128_RESET_DISTRIBUTION_CACHE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetDistributionCacheErrorBody
```

**Async**

```python
try:
    await async_client.distributions.reset_distribution_cache(
        XAmzTargetResetDistributionCache.LIGHTSAIL_20161128_RESET_DISTRIBUTION_CACHE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetDistributionCacheErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[ResetDistributionCacheErrorBody](amazon_lightsail/errors/reset_distribution_cache_error.py)&#93;</code>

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
<summary><code>def update_distribution(x_amz_target: XAmzTargetUpdateDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.update_distribution(XAmzTargetUpdateDistribution.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionErrorBody
```

**Async**

```python
try:
    await async_client.distributions.update_distribution(
        XAmzTargetUpdateDistribution.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateDistributionErrorBody](amazon_lightsail/errors/update_distribution_error.py)&#93;</code>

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
<summary><code>def update_distribution_bundle(x_amz_target: XAmzTargetUpdateDistributionBundleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.distributions.update_distribution_bundle(
        XAmzTargetUpdateDistributionBundle.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION_BUNDLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionBundleErrorBody
```

**Async**

```python
try:
    await async_client.distributions.update_distribution_bundle(
        XAmzTargetUpdateDistributionBundle.LIGHTSAIL_20161128_UPDATE_DISTRIBUTION_BUNDLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionBundleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateDistributionBundleErrorBody](amazon_lightsail/errors/update_distribution_bundle_error.py)&#93;</code>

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
<summary><code>def create_domain(x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.create_domain(XAmzTargetAmazonLightsailDomainsApi.LIGHTSAIL_20161128_CREATE_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
```

**Async**

```python
try:
    await async_client.domains.create_domain(XAmzTargetAmazonLightsailDomainsApi.LIGHTSAIL_20161128_CREATE_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDomainErrorBody](amazon_lightsail/errors/create_domain_error.py)&#93;</code>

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
<summary><code>def create_domain_entry(x_amz_target: XAmzTargetCreateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.create_domain_entry(XAmzTargetCreateDomainEntry.LIGHTSAIL_20161128_CREATE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainEntryErrorBody
```

**Async**

```python
try:
    await async_client.domains.create_domain_entry(XAmzTargetCreateDomainEntry.LIGHTSAIL_20161128_CREATE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainEntryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDomainEntryErrorBody](amazon_lightsail/errors/create_domain_entry_error.py)&#93;</code>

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
<summary><code>def delete_domain(x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.delete_domain(XAmzTargetDeleteDomain.LIGHTSAIL_20161128_DELETE_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
```

**Async**

```python
try:
    await async_client.domains.delete_domain(XAmzTargetDeleteDomain.LIGHTSAIL_20161128_DELETE_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteDomainErrorBody](amazon_lightsail/errors/delete_domain_error.py)&#93;</code>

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
<summary><code>def delete_domain_entry(x_amz_target: XAmzTargetDeleteDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.delete_domain_entry(XAmzTargetDeleteDomainEntry.LIGHTSAIL_20161128_DELETE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainEntryErrorBody
```

**Async**

```python
try:
    await async_client.domains.delete_domain_entry(XAmzTargetDeleteDomainEntry.LIGHTSAIL_20161128_DELETE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainEntryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteDomainEntryErrorBody](amazon_lightsail/errors/delete_domain_entry_error.py)&#93;</code>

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
<summary><code>def get_domain(x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.get_domain(XAmzTargetGetDomain.LIGHTSAIL_20161128_GET_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainErrorBody
```

**Async**

```python
try:
    await async_client.domains.get_domain(XAmzTargetGetDomain.LIGHTSAIL_20161128_GET_DOMAIN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDomainErrorBody](amazon_lightsail/errors/get_domain_error.py)&#93;</code>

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
<summary><code>def get_domains(x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.get_domains(XAmzTargetGetDomains.LIGHTSAIL_20161128_GET_DOMAINS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainsErrorBody
```

**Async**

```python
try:
    await async_client.domains.get_domains(XAmzTargetGetDomains.LIGHTSAIL_20161128_GET_DOMAINS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDomainsErrorBody](amazon_lightsail/errors/get_domains_error.py)&#93;</code>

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
<summary><code>def update_domain_entry(x_amz_target: XAmzTargetUpdateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.domains.update_domain_entry(XAmzTargetUpdateDomainEntry.LIGHTSAIL_20161128_UPDATE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainEntryErrorBody
```

**Async**

```python
try:
    await async_client.domains.update_domain_entry(XAmzTargetUpdateDomainEntry.LIGHTSAIL_20161128_UPDATE_DOMAIN_ENTRY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainEntryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateDomainEntryErrorBody](amazon_lightsail/errors/update_domain_entry_error.py)&#93;</code>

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
<summary><code>def attach_instances_to_load_balancer(x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.attach_instances_to_load_balancer(
        XAmzTargetAmazonLightsailInstancesApi.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachInstancesToLoadBalancerErrorBody
```

**Async**

```python
try:
    await async_client.instances.attach_instances_to_load_balancer(
        XAmzTargetAmazonLightsailInstancesApi.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachInstancesToLoadBalancerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachInstancesToLoadBalancerErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer_error.py)&#93;</code>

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
<summary><code>def close_instance_public_ports(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.close_instance_public_ports(
        XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CloseInstancePublicPortsErrorBody
```

**Async**

```python
try:
    await async_client.instances.close_instance_public_ports(
        XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CloseInstancePublicPortsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CloseInstancePublicPortsErrorBody](amazon_lightsail/errors/close_instance_public_ports_error.py)&#93;</code>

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
<summary><code>def create_instances(x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.create_instances(XAmzTargetCreateInstances.LIGHTSAIL_20161128_CREATE_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesErrorBody
```

**Async**

```python
try:
    await async_client.instances.create_instances(XAmzTargetCreateInstances.LIGHTSAIL_20161128_CREATE_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateInstancesErrorBody](amazon_lightsail/errors/create_instances_error.py)&#93;</code>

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
<summary><code>def create_instances_from_snapshot(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.create_instances_from_snapshot(
        XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesFromSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.instances.create_instances_from_snapshot(
        XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesFromSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateInstancesFromSnapshotErrorBody](amazon_lightsail/errors/create_instances_from_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_instance(x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.delete_instance(XAmzTargetDeleteInstance.LIGHTSAIL_20161128_DELETE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instances.delete_instance(XAmzTargetDeleteInstance.LIGHTSAIL_20161128_DELETE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteInstanceErrorBody](amazon_lightsail/errors/delete_instance_error.py)&#93;</code>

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
<summary><code>def detach_instances_from_load_balancer(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.detach_instances_from_load_balancer(
        XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachInstancesFromLoadBalancerErrorBody
```

**Async**

```python
try:
    await async_client.instances.detach_instances_from_load_balancer(
        XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachInstancesFromLoadBalancerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachInstancesFromLoadBalancerErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer_error.py)&#93;</code>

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
<summary><code>def get_instance(x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instance(XAmzTargetGetInstance.LIGHTSAIL_20161128_GET_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instance(XAmzTargetGetInstance.LIGHTSAIL_20161128_GET_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceErrorBody](amazon_lightsail/errors/get_instance_error.py)&#93;</code>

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
<summary><code>def get_instance_access_details(x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instance_access_details(
        XAmzTargetGetInstanceAccessDetails.LIGHTSAIL_20161128_GET_INSTANCE_ACCESS_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceAccessDetailsErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instance_access_details(
        XAmzTargetGetInstanceAccessDetails.LIGHTSAIL_20161128_GET_INSTANCE_ACCESS_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceAccessDetailsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceAccessDetailsErrorBody](amazon_lightsail/errors/get_instance_access_details_error.py)&#93;</code>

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
<summary><code>def get_instance_metric_data(x_amz_target: XAmzTargetGetInstanceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instance_metric_data(
        XAmzTargetGetInstanceMetricData.LIGHTSAIL_20161128_GET_INSTANCE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instance_metric_data(
        XAmzTargetGetInstanceMetricData.LIGHTSAIL_20161128_GET_INSTANCE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceMetricDataErrorBody](amazon_lightsail/errors/get_instance_metric_data_error.py)&#93;</code>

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
<summary><code>def get_instance_port_states(x_amz_target: XAmzTargetGetInstancePortStatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instance_port_states(
        XAmzTargetGetInstancePortStates.LIGHTSAIL_20161128_GET_INSTANCE_PORT_STATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstancePortStatesErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instance_port_states(
        XAmzTargetGetInstancePortStates.LIGHTSAIL_20161128_GET_INSTANCE_PORT_STATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstancePortStatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstancePortStatesErrorBody](amazon_lightsail/errors/get_instance_port_states_error.py)&#93;</code>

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
<summary><code>def get_instance_state(x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instance_state(XAmzTargetGetInstanceState.LIGHTSAIL_20161128_GET_INSTANCE_STATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceStateErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instance_state(XAmzTargetGetInstanceState.LIGHTSAIL_20161128_GET_INSTANCE_STATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceStateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceStateErrorBody](amazon_lightsail/errors/get_instance_state_error.py)&#93;</code>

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
<summary><code>def get_instances(x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.get_instances(XAmzTargetGetInstances.LIGHTSAIL_20161128_GET_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstancesErrorBody
```

**Async**

```python
try:
    await async_client.instances.get_instances(XAmzTargetGetInstances.LIGHTSAIL_20161128_GET_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstancesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstancesErrorBody](amazon_lightsail/errors/get_instances_error.py)&#93;</code>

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
<summary><code>def open_instance_public_ports(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.open_instance_public_ports(
        XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OpenInstancePublicPortsErrorBody
```

**Async**

```python
try:
    await async_client.instances.open_instance_public_ports(
        XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OpenInstancePublicPortsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[OpenInstancePublicPortsErrorBody](amazon_lightsail/errors/open_instance_public_ports_error.py)&#93;</code>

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
<summary><code>def put_instance_public_ports(x_amz_target: XAmzTargetPutInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.put_instance_public_ports(
        XAmzTargetPutInstancePublicPorts.LIGHTSAIL_20161128_PUT_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutInstancePublicPortsErrorBody
```

**Async**

```python
try:
    await async_client.instances.put_instance_public_ports(
        XAmzTargetPutInstancePublicPorts.LIGHTSAIL_20161128_PUT_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutInstancePublicPortsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[PutInstancePublicPortsErrorBody](amazon_lightsail/errors/put_instance_public_ports_error.py)&#93;</code>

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
<summary><code>def reboot_instance(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.reboot_instance(XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instances.reboot_instance(XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[RebootInstanceErrorBody](amazon_lightsail/errors/reboot_instance_error.py)&#93;</code>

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
<summary><code>def setup_instance_https(x_amz_target: XAmzTargetSetupInstanceHttpsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.setup_instance_https(XAmzTargetSetupInstanceHttps.LIGHTSAIL_20161128_SETUP_INSTANCE_HTTPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetupInstanceHttpsErrorBody
```

**Async**

```python
try:
    await async_client.instances.setup_instance_https(
        XAmzTargetSetupInstanceHttps.LIGHTSAIL_20161128_SETUP_INSTANCE_HTTPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetupInstanceHttpsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[SetupInstanceHttpsErrorBody](amazon_lightsail/errors/setup_instance_https_error.py)&#93;</code>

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
<summary><code>def start_instance(x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.start_instance(XAmzTargetStartInstance.LIGHTSAIL_20161128_START_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instances.start_instance(XAmzTargetStartInstance.LIGHTSAIL_20161128_START_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StartInstanceErrorBody](amazon_lightsail/errors/start_instance_error.py)&#93;</code>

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
<summary><code>def stop_instance(x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.stop_instance(XAmzTargetStopInstance.LIGHTSAIL_20161128_STOP_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instances.stop_instance(XAmzTargetStopInstance.LIGHTSAIL_20161128_STOP_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StopInstanceErrorBody](amazon_lightsail/errors/stop_instance_error.py)&#93;</code>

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
<summary><code>def update_instance_metadata_options(x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.instances.update_instance_metadata_options(
        XAmzTargetUpdateInstanceMetadataOptions.LIGHTSAIL_20161128_UPDATE_INSTANCE_METADATA_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceMetadataOptionsErrorBody
```

**Async**

```python
try:
    await async_client.instances.update_instance_metadata_options(
        XAmzTargetUpdateInstanceMetadataOptions.LIGHTSAIL_20161128_UPDATE_INSTANCE_METADATA_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceMetadataOptionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateInstanceMetadataOptionsErrorBody](amazon_lightsail/errors/update_instance_metadata_options_error.py)&#93;</code>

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
<summary><code>def create_key_pair(x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.create_key_pair(XAmzTargetAmazonLightsailKeypairsApi.LIGHTSAIL_20161128_CREATE_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateKeyPairErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.create_key_pair(XAmzTargetAmazonLightsailKeypairsApi.LIGHTSAIL_20161128_CREATE_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateKeyPairErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateKeyPairErrorBody](amazon_lightsail/errors/create_key_pair_error.py)&#93;</code>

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
<summary><code>def delete_key_pair(x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.delete_key_pair(XAmzTargetDeleteKeyPair.LIGHTSAIL_20161128_DELETE_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteKeyPairErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.delete_key_pair(XAmzTargetDeleteKeyPair.LIGHTSAIL_20161128_DELETE_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteKeyPairErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteKeyPairErrorBody](amazon_lightsail/errors/delete_key_pair_error.py)&#93;</code>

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
<summary><code>def download_default_key_pair(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.download_default_key_pair(
        XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DownloadDefaultKeyPairErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.download_default_key_pair(
        XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DownloadDefaultKeyPairErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DownloadDefaultKeyPairErrorBody](amazon_lightsail/errors/download_default_key_pair_error.py)&#93;</code>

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
<summary><code>def get_key_pair(x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.get_key_pair(XAmzTargetGetKeyPair.LIGHTSAIL_20161128_GET_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyPairErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.get_key_pair(XAmzTargetGetKeyPair.LIGHTSAIL_20161128_GET_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyPairErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetKeyPairErrorBody](amazon_lightsail/errors/get_key_pair_error.py)&#93;</code>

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
<summary><code>def get_key_pairs(x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.get_key_pairs(XAmzTargetGetKeyPairs.LIGHTSAIL_20161128_GET_KEY_PAIRS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyPairsErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.get_key_pairs(XAmzTargetGetKeyPairs.LIGHTSAIL_20161128_GET_KEY_PAIRS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyPairsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetKeyPairsErrorBody](amazon_lightsail/errors/get_key_pairs_error.py)&#93;</code>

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
<summary><code>def import_key_pair(x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.keypairs.import_key_pair(XAmzTargetImportKeyPair.LIGHTSAIL_20161128_IMPORT_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportKeyPairErrorBody
```

**Async**

```python
try:
    await async_client.keypairs.import_key_pair(XAmzTargetImportKeyPair.LIGHTSAIL_20161128_IMPORT_KEY_PAIR)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportKeyPairErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[ImportKeyPairErrorBody](amazon_lightsail/errors/import_key_pair_error.py)&#93;</code>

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
<summary><code>def attach_instances_to_load_balancer2(x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.attach_instances_to_load_balancer2(
        XAmzTargetAttachInstancesToLoadBalancer.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachInstancesToLoadBalancer2ErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.attach_instances_to_load_balancer2(
        XAmzTargetAttachInstancesToLoadBalancer.LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachInstancesToLoadBalancer2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachInstancesToLoadBalancer2ErrorBody](amazon_lightsail/errors/attach_instances_to_load_balancer2_error.py)&#93;</code>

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
<summary><code>def create_load_balancer(x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.create_load_balancer(
        XAmzTargetAmazonLightsailLoadBalancersApi.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoadBalancerErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.create_load_balancer(
        XAmzTargetAmazonLightsailLoadBalancersApi.LIGHTSAIL_20161128_CREATE_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoadBalancerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateLoadBalancerErrorBody](amazon_lightsail/errors/create_load_balancer_error.py)&#93;</code>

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
<summary><code>def delete_load_balancer(x_amz_target: XAmzTargetDeleteLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.delete_load_balancer(XAmzTargetDeleteLoadBalancer.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoadBalancerErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.delete_load_balancer(
        XAmzTargetDeleteLoadBalancer.LIGHTSAIL_20161128_DELETE_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoadBalancerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteLoadBalancerErrorBody](amazon_lightsail/errors/delete_load_balancer_error.py)&#93;</code>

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
<summary><code>def detach_instances_from_load_balancer2(x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.detach_instances_from_load_balancer2(
        XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachInstancesFromLoadBalancer2ErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.detach_instances_from_load_balancer2(
        XAmzTargetDetachInstancesFromLoadBalancer.LIGHTSAIL_20161128_DETACH_INSTANCES_FROM_LOAD_BALANCER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachInstancesFromLoadBalancer2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachInstancesFromLoadBalancer2ErrorBody](amazon_lightsail/errors/detach_instances_from_load_balancer2_error.py)&#93;</code>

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
<summary><code>def get_load_balancer(x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.get_load_balancer(XAmzTargetGetLoadBalancer.LIGHTSAIL_20161128_GET_LOAD_BALANCER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.get_load_balancer(XAmzTargetGetLoadBalancer.LIGHTSAIL_20161128_GET_LOAD_BALANCER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetLoadBalancerErrorBody](amazon_lightsail/errors/get_load_balancer_error.py)&#93;</code>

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
<summary><code>def get_load_balancer_metric_data(x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.get_load_balancer_metric_data(
        XAmzTargetGetLoadBalancerMetricData.LIGHTSAIL_20161128_GET_LOAD_BALANCER_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.get_load_balancer_metric_data(
        XAmzTargetGetLoadBalancerMetricData.LIGHTSAIL_20161128_GET_LOAD_BALANCER_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetLoadBalancerMetricDataErrorBody](amazon_lightsail/errors/get_load_balancer_metric_data_error.py)&#93;</code>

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
<summary><code>def get_load_balancer_tls_policies(x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.get_load_balancer_tls_policies(
        XAmzTargetGetLoadBalancerTlsPolicies.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerTlsPoliciesErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.get_load_balancer_tls_policies(
        XAmzTargetGetLoadBalancerTlsPolicies.LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancerTlsPoliciesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetLoadBalancerTlsPoliciesErrorBody](amazon_lightsail/errors/get_load_balancer_tls_policies_error.py)&#93;</code>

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
<summary><code>def get_load_balancers(x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.get_load_balancers(XAmzTargetGetLoadBalancers.LIGHTSAIL_20161128_GET_LOAD_BALANCERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancersErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.get_load_balancers(
        XAmzTargetGetLoadBalancers.LIGHTSAIL_20161128_GET_LOAD_BALANCERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoadBalancersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetLoadBalancersErrorBody](amazon_lightsail/errors/get_load_balancers_error.py)&#93;</code>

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
<summary><code>def update_load_balancer_attribute(x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.load_balancers.update_load_balancer_attribute(
        XAmzTargetUpdateLoadBalancerAttribute.LIGHTSAIL_20161128_UPDATE_LOAD_BALANCER_ATTRIBUTE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLoadBalancerAttributeErrorBody
```

**Async**

```python
try:
    await async_client.load_balancers.update_load_balancer_attribute(
        XAmzTargetUpdateLoadBalancerAttribute.LIGHTSAIL_20161128_UPDATE_LOAD_BALANCER_ATTRIBUTE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLoadBalancerAttributeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateLoadBalancerAttributeErrorBody](amazon_lightsail/errors/update_load_balancer_attribute_error.py)&#93;</code>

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
<summary><code>def allocate_static_ip(x_amz_target: XAmzTargetAmazonLightsailOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.allocate_static_ip(XAmzTargetAmazonLightsailOperationsApi.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AllocateStaticIpErrorBody
```

**Async**

```python
try:
    await async_client.operations.allocate_static_ip(
        XAmzTargetAmazonLightsailOperationsApi.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AllocateStaticIpErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AllocateStaticIpErrorBody](amazon_lightsail/errors/allocate_static_ip_error.py)&#93;</code>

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
<summary><code>def close_instance_public_ports2(x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.close_instance_public_ports2(
        XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CloseInstancePublicPorts2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.close_instance_public_ports2(
        XAmzTargetCloseInstancePublicPorts.LIGHTSAIL_20161128_CLOSE_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CloseInstancePublicPorts2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CloseInstancePublicPorts2ErrorBody](amazon_lightsail/errors/close_instance_public_ports2_error.py)&#93;</code>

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
<summary><code>def copy_snapshot(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.copy_snapshot(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopySnapshotErrorBody
```

**Async**

```python
try:
    await async_client.operations.copy_snapshot(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopySnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CopySnapshotErrorBody](amazon_lightsail/errors/copy_snapshot_error.py)&#93;</code>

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
<summary><code>def download_default_key_pair2(x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.download_default_key_pair2(
        XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DownloadDefaultKeyPair2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.download_default_key_pair2(
        XAmzTargetDownloadDefaultKeyPair.LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DownloadDefaultKeyPair2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DownloadDefaultKeyPair2ErrorBody](amazon_lightsail/errors/download_default_key_pair2_error.py)&#93;</code>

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
<summary><code>def get_operation(x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_operation(XAmzTargetGetOperation.LIGHTSAIL_20161128_GET_OPERATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_operation(XAmzTargetGetOperation.LIGHTSAIL_20161128_GET_OPERATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetOperationErrorBody](amazon_lightsail/errors/get_operation_error.py)&#93;</code>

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
<summary><code>def get_operations(x_amz_target: XAmzTargetGetOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_operations(XAmzTargetGetOperations.LIGHTSAIL_20161128_GET_OPERATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_operations(XAmzTargetGetOperations.LIGHTSAIL_20161128_GET_OPERATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetOperationsErrorBody](amazon_lightsail/errors/get_operations_error.py)&#93;</code>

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
<summary><code>def get_operations_for_resource(x_amz_target: XAmzTargetGetOperationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_operations_for_resource(
        XAmzTargetGetOperationsForResource.LIGHTSAIL_20161128_GET_OPERATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_operations_for_resource(
        XAmzTargetGetOperationsForResource.LIGHTSAIL_20161128_GET_OPERATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOperationsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetOperationsForResourceErrorBody](amazon_lightsail/errors/get_operations_for_resource_error.py)&#93;</code>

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
<summary><code>def is_vpc_peered2(x_amz_target: XAmzTargetIsVpcPeeredOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.is_vpc_peered2(XAmzTargetIsVpcPeered.LIGHTSAIL_20161128_IS_VPC_PEERED)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsVpcPeered2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.is_vpc_peered2(XAmzTargetIsVpcPeered.LIGHTSAIL_20161128_IS_VPC_PEERED)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsVpcPeered2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[IsVpcPeered2ErrorBody](amazon_lightsail/errors/is_vpc_peered2_error.py)&#93;</code>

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
<summary><code>def open_instance_public_ports2(x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.open_instance_public_ports2(
        XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OpenInstancePublicPorts2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.open_instance_public_ports2(
        XAmzTargetOpenInstancePublicPorts.LIGHTSAIL_20161128_OPEN_INSTANCE_PUBLIC_PORTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OpenInstancePublicPorts2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[OpenInstancePublicPorts2ErrorBody](amazon_lightsail/errors/open_instance_public_ports2_error.py)&#93;</code>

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
<summary><code>def peer_vpc2(x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.peer_vpc2(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PeerVpc2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.peer_vpc2(XAmzTargetPeerVpc.LIGHTSAIL_20161128_PEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PeerVpc2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[PeerVpc2ErrorBody](amazon_lightsail/errors/peer_vpc2_error.py)&#93;</code>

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
<summary><code>def reboot_instance2(x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.reboot_instance2(XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootInstance2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.reboot_instance2(XAmzTargetRebootInstance.LIGHTSAIL_20161128_REBOOT_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootInstance2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[RebootInstance2ErrorBody](amazon_lightsail/errors/reboot_instance2_error.py)&#93;</code>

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
<summary><code>def reboot_relational_database(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.reboot_relational_database(
        XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.operations.reboot_relational_database(
        XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[RebootRelationalDatabaseErrorBody](amazon_lightsail/errors/reboot_relational_database_error.py)&#93;</code>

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
<summary><code>def release_static_ip(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.release_static_ip(XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReleaseStaticIpErrorBody
```

**Async**

```python
try:
    await async_client.operations.release_static_ip(XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReleaseStaticIpErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[ReleaseStaticIpErrorBody](amazon_lightsail/errors/release_static_ip_error.py)&#93;</code>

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
<summary><code>def unpeer_vpc2(x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.unpeer_vpc2(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpeerVpc2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.unpeer_vpc2(XAmzTargetUnpeerVpc.LIGHTSAIL_20161128_UNPEER_VPC)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnpeerVpc2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UnpeerVpc2ErrorBody](amazon_lightsail/errors/unpeer_vpc2_error.py)&#93;</code>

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
<summary><code>def get_regions(x_amz_target: XAmzTargetAmazonLightsailRegionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.regions.get_regions(XAmzTargetAmazonLightsailRegionsApi.LIGHTSAIL_20161128_GET_REGIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegionsErrorBody
```

**Async**

```python
try:
    await async_client.regions.get_regions(XAmzTargetAmazonLightsailRegionsApi.LIGHTSAIL_20161128_GET_REGIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRegionsErrorBody](amazon_lightsail/errors/get_regions_error.py)&#93;</code>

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
<summary><code>def create_relational_database(x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.create_relational_database(
        XAmzTargetAmazonLightsailRelationalDatabasesApi.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.create_relational_database(
        XAmzTargetAmazonLightsailRelationalDatabasesApi.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateRelationalDatabaseErrorBody](amazon_lightsail/errors/create_relational_database_error.py)&#93;</code>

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
<summary><code>def create_relational_database_from_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.create_relational_database_from_snapshot(
        XAmzTargetCreateRelationalDatabaseFromSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseFromSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.create_relational_database_from_snapshot(
        XAmzTargetCreateRelationalDatabaseFromSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseFromSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateRelationalDatabaseFromSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_from_snapshot_error.py)&#93;</code>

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
<summary><code>def create_relational_database_snapshot(x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.create_relational_database_snapshot(
        XAmzTargetCreateRelationalDatabaseSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.create_relational_database_snapshot(
        XAmzTargetCreateRelationalDatabaseSnapshot.LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRelationalDatabaseSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/create_relational_database_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_relational_database(x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.delete_relational_database(
        XAmzTargetDeleteRelationalDatabase.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.delete_relational_database(
        XAmzTargetDeleteRelationalDatabase.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteRelationalDatabaseErrorBody](amazon_lightsail/errors/delete_relational_database_error.py)&#93;</code>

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
<summary><code>def delete_relational_database_snapshot(x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.delete_relational_database_snapshot(
        XAmzTargetDeleteRelationalDatabaseSnapshot.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.delete_relational_database_snapshot(
        XAmzTargetDeleteRelationalDatabaseSnapshot.LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRelationalDatabaseSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/delete_relational_database_snapshot_error.py)&#93;</code>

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
<summary><code>def get_relational_database(x_amz_target: XAmzTargetGetRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database(
        XAmzTargetGetRelationalDatabase.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database(
        XAmzTargetGetRelationalDatabase.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseErrorBody](amazon_lightsail/errors/get_relational_database_error.py)&#93;</code>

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
<summary><code>def get_relational_database_blueprints(x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_blueprints(
        XAmzTargetGetRelationalDatabaseBlueprints.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BLUEPRINTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseBlueprintsErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_blueprints(
        XAmzTargetGetRelationalDatabaseBlueprints.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BLUEPRINTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseBlueprintsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseBlueprintsErrorBody](amazon_lightsail/errors/get_relational_database_blueprints_error.py)&#93;</code>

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
<summary><code>def get_relational_database_bundles(x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_bundles(
        XAmzTargetGetRelationalDatabaseBundles.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BUNDLES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseBundlesErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_bundles(
        XAmzTargetGetRelationalDatabaseBundles.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BUNDLES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseBundlesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseBundlesErrorBody](amazon_lightsail/errors/get_relational_database_bundles_error.py)&#93;</code>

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
<summary><code>def get_relational_database_events(x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_events(
        XAmzTargetGetRelationalDatabaseEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseEventsErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_events(
        XAmzTargetGetRelationalDatabaseEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseEventsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseEventsErrorBody](amazon_lightsail/errors/get_relational_database_events_error.py)&#93;</code>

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
<summary><code>def get_relational_database_log_events(x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_log_events(
        XAmzTargetGetRelationalDatabaseLogEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseLogEventsErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_log_events(
        XAmzTargetGetRelationalDatabaseLogEvents.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseLogEventsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseLogEventsErrorBody](amazon_lightsail/errors/get_relational_database_log_events_error.py)&#93;</code>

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
<summary><code>def get_relational_database_log_streams(x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_log_streams(
        XAmzTargetGetRelationalDatabaseLogStreams.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_STREAMS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseLogStreamsErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_log_streams(
        XAmzTargetGetRelationalDatabaseLogStreams.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_STREAMS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseLogStreamsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseLogStreamsErrorBody](amazon_lightsail/errors/get_relational_database_log_streams_error.py)&#93;</code>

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
<summary><code>def get_relational_database_master_user_password(x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_master_user_password(
        XAmzTargetGetRelationalDatabaseMasterUserPassword.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_MASTER_USER_PASSWORD,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseMasterUserPasswordErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_master_user_password(
        XAmzTargetGetRelationalDatabaseMasterUserPassword.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_MASTER_USER_PASSWORD,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseMasterUserPasswordErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseMasterUserPasswordErrorBody](amazon_lightsail/errors/get_relational_database_master_user_password_error.py)&#93;</code>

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
<summary><code>def get_relational_database_metric_data(x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_metric_data(
        XAmzTargetGetRelationalDatabaseMetricData.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseMetricDataErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_metric_data(
        XAmzTargetGetRelationalDatabaseMetricData.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_METRIC_DATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseMetricDataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseMetricDataErrorBody](amazon_lightsail/errors/get_relational_database_metric_data_error.py)&#93;</code>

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
<summary><code>def get_relational_database_parameters(x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_parameters(
        XAmzTargetGetRelationalDatabaseParameters.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_PARAMETERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseParametersErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_parameters(
        XAmzTargetGetRelationalDatabaseParameters.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_PARAMETERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseParametersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/get_relational_database_parameters_error.py)&#93;</code>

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
<summary><code>def get_relational_database_snapshot(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_snapshot(
        XAmzTargetGetRelationalDatabaseSnapshot.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_snapshot(
        XAmzTargetGetRelationalDatabaseSnapshot.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseSnapshotErrorBody](amazon_lightsail/errors/get_relational_database_snapshot_error.py)&#93;</code>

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
<summary><code>def get_relational_database_snapshots(x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_database_snapshots(
        XAmzTargetGetRelationalDatabaseSnapshots.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseSnapshotsErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_database_snapshots(
        XAmzTargetGetRelationalDatabaseSnapshots.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabaseSnapshotsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabaseSnapshotsErrorBody](amazon_lightsail/errors/get_relational_database_snapshots_error.py)&#93;</code>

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
<summary><code>def get_relational_databases(x_amz_target: XAmzTargetGetRelationalDatabasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.get_relational_databases(
        XAmzTargetGetRelationalDatabases.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabasesErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.get_relational_databases(
        XAmzTargetGetRelationalDatabases.LIGHTSAIL_20161128_GET_RELATIONAL_DATABASES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRelationalDatabasesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetRelationalDatabasesErrorBody](amazon_lightsail/errors/get_relational_databases_error.py)&#93;</code>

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
<summary><code>def reboot_relational_database2(x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.reboot_relational_database2(
        XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootRelationalDatabase2ErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.reboot_relational_database2(
        XAmzTargetRebootRelationalDatabase.LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootRelationalDatabase2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[RebootRelationalDatabase2ErrorBody](amazon_lightsail/errors/reboot_relational_database2_error.py)&#93;</code>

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
<summary><code>def start_relational_database(x_amz_target: XAmzTargetStartRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.start_relational_database(
        XAmzTargetStartRelationalDatabase.LIGHTSAIL_20161128_START_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.start_relational_database(
        XAmzTargetStartRelationalDatabase.LIGHTSAIL_20161128_START_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StartRelationalDatabaseErrorBody](amazon_lightsail/errors/start_relational_database_error.py)&#93;</code>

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
<summary><code>def stop_relational_database(x_amz_target: XAmzTargetStopRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.stop_relational_database(
        XAmzTargetStopRelationalDatabase.LIGHTSAIL_20161128_STOP_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.stop_relational_database(
        XAmzTargetStopRelationalDatabase.LIGHTSAIL_20161128_STOP_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[StopRelationalDatabaseErrorBody](amazon_lightsail/errors/stop_relational_database_error.py)&#93;</code>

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
<summary><code>def update_relational_database(x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.update_relational_database(
        XAmzTargetUpdateRelationalDatabase.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelationalDatabaseErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.update_relational_database(
        XAmzTargetUpdateRelationalDatabase.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelationalDatabaseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateRelationalDatabaseErrorBody](amazon_lightsail/errors/update_relational_database_error.py)&#93;</code>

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
<summary><code>def update_relational_database_parameters(x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.relational_databases.update_relational_database_parameters(
        XAmzTargetUpdateRelationalDatabaseParameters.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE_PARAMETERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelationalDatabaseParametersErrorBody
```

**Async**

```python
try:
    await async_client.relational_databases.update_relational_database_parameters(
        XAmzTargetUpdateRelationalDatabaseParameters.LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE_PARAMETERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelationalDatabaseParametersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UpdateRelationalDatabaseParametersErrorBody](amazon_lightsail/errors/update_relational_database_parameters_error.py)&#93;</code>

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
<summary><code>def get_setup_history(x_amz_target: XAmzTargetAmazonLightsailSetupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.setup.get_setup_history(XAmzTargetAmazonLightsailSetupApi.LIGHTSAIL_20161128_GET_SETUP_HISTORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSetupHistoryErrorBody
```

**Async**

```python
try:
    await async_client.setup.get_setup_history(XAmzTargetAmazonLightsailSetupApi.LIGHTSAIL_20161128_GET_SETUP_HISTORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSetupHistoryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetSetupHistoryErrorBody](amazon_lightsail/errors/get_setup_history_error.py)&#93;</code>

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
<summary><code>def copy_snapshot2(x_amz_target: XAmzTargetCopySnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.copy_snapshot2(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopySnapshot2ErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.copy_snapshot2(XAmzTargetCopySnapshot.LIGHTSAIL_20161128_COPY_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopySnapshot2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CopySnapshot2ErrorBody](amazon_lightsail/errors/copy_snapshot2_error.py)&#93;</code>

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
<summary><code>def create_disk_from_snapshot(x_amz_target: XAmzTargetCreateDiskFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.create_disk_from_snapshot(
        XAmzTargetCreateDiskFromSnapshot.LIGHTSAIL_20161128_CREATE_DISK_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskFromSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.create_disk_from_snapshot(
        XAmzTargetCreateDiskFromSnapshot.LIGHTSAIL_20161128_CREATE_DISK_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskFromSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDiskFromSnapshotErrorBody](amazon_lightsail/errors/create_disk_from_snapshot_error.py)&#93;</code>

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
<summary><code>def create_disk_snapshot(x_amz_target: XAmzTargetCreateDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.create_disk_snapshot(XAmzTargetCreateDiskSnapshot.LIGHTSAIL_20161128_CREATE_DISK_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.create_disk_snapshot(
        XAmzTargetCreateDiskSnapshot.LIGHTSAIL_20161128_CREATE_DISK_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDiskSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateDiskSnapshotErrorBody](amazon_lightsail/errors/create_disk_snapshot_error.py)&#93;</code>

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
<summary><code>def create_instance_snapshot(x_amz_target: XAmzTargetCreateInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.create_instance_snapshot(
        XAmzTargetCreateInstanceSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.create_instance_snapshot(
        XAmzTargetCreateInstanceSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateInstanceSnapshotErrorBody](amazon_lightsail/errors/create_instance_snapshot_error.py)&#93;</code>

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
<summary><code>def create_instances_from_snapshot2(x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.create_instances_from_snapshot2(
        XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesFromSnapshot2ErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.create_instances_from_snapshot2(
        XAmzTargetCreateInstancesFromSnapshot.LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstancesFromSnapshot2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[CreateInstancesFromSnapshot2ErrorBody](amazon_lightsail/errors/create_instances_from_snapshot2_error.py)&#93;</code>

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
<summary><code>def delete_auto_snapshot(x_amz_target: XAmzTargetDeleteAutoSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.delete_auto_snapshot(XAmzTargetDeleteAutoSnapshot.LIGHTSAIL_20161128_DELETE_AUTO_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAutoSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.delete_auto_snapshot(
        XAmzTargetDeleteAutoSnapshot.LIGHTSAIL_20161128_DELETE_AUTO_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAutoSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteAutoSnapshotErrorBody](amazon_lightsail/errors/delete_auto_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_disk_snapshot(x_amz_target: XAmzTargetDeleteDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.delete_disk_snapshot(XAmzTargetDeleteDiskSnapshot.LIGHTSAIL_20161128_DELETE_DISK_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiskSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.delete_disk_snapshot(
        XAmzTargetDeleteDiskSnapshot.LIGHTSAIL_20161128_DELETE_DISK_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDiskSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteDiskSnapshotErrorBody](amazon_lightsail/errors/delete_disk_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_instance_snapshot(x_amz_target: XAmzTargetDeleteInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.delete_instance_snapshot(
        XAmzTargetDeleteInstanceSnapshot.LIGHTSAIL_20161128_DELETE_INSTANCE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.delete_instance_snapshot(
        XAmzTargetDeleteInstanceSnapshot.LIGHTSAIL_20161128_DELETE_INSTANCE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DeleteInstanceSnapshotErrorBody](amazon_lightsail/errors/delete_instance_snapshot_error.py)&#93;</code>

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
<summary><code>def export_snapshot(x_amz_target: XAmzTargetAmazonLightsailSnapshotsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.export_snapshot(XAmzTargetAmazonLightsailSnapshotsApi.LIGHTSAIL_20161128_EXPORT_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExportSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.export_snapshot(
        XAmzTargetAmazonLightsailSnapshotsApi.LIGHTSAIL_20161128_EXPORT_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExportSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[ExportSnapshotErrorBody](amazon_lightsail/errors/export_snapshot_error.py)&#93;</code>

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
<summary><code>def get_auto_snapshots(x_amz_target: XAmzTargetGetAutoSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_auto_snapshots(XAmzTargetGetAutoSnapshots.LIGHTSAIL_20161128_GET_AUTO_SNAPSHOTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutoSnapshotsErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_auto_snapshots(XAmzTargetGetAutoSnapshots.LIGHTSAIL_20161128_GET_AUTO_SNAPSHOTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutoSnapshotsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetAutoSnapshotsErrorBody](amazon_lightsail/errors/get_auto_snapshots_error.py)&#93;</code>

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
<summary><code>def get_disk_snapshot(x_amz_target: XAmzTargetGetDiskSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_disk_snapshot(XAmzTargetGetDiskSnapshot.LIGHTSAIL_20161128_GET_DISK_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_disk_snapshot(XAmzTargetGetDiskSnapshot.LIGHTSAIL_20161128_GET_DISK_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDiskSnapshotErrorBody](amazon_lightsail/errors/get_disk_snapshot_error.py)&#93;</code>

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
<summary><code>def get_disk_snapshots(x_amz_target: XAmzTargetGetDiskSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_disk_snapshots(XAmzTargetGetDiskSnapshots.LIGHTSAIL_20161128_GET_DISK_SNAPSHOTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskSnapshotsErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_disk_snapshots(XAmzTargetGetDiskSnapshots.LIGHTSAIL_20161128_GET_DISK_SNAPSHOTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDiskSnapshotsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetDiskSnapshotsErrorBody](amazon_lightsail/errors/get_disk_snapshots_error.py)&#93;</code>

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
<summary><code>def get_export_snapshot_records(x_amz_target: XAmzTargetGetExportSnapshotRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_export_snapshot_records(
        XAmzTargetGetExportSnapshotRecords.LIGHTSAIL_20161128_GET_EXPORT_SNAPSHOT_RECORDS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExportSnapshotRecordsErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_export_snapshot_records(
        XAmzTargetGetExportSnapshotRecords.LIGHTSAIL_20161128_GET_EXPORT_SNAPSHOT_RECORDS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExportSnapshotRecordsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetExportSnapshotRecordsErrorBody](amazon_lightsail/errors/get_export_snapshot_records_error.py)&#93;</code>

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
<summary><code>def get_instance_snapshot(x_amz_target: XAmzTargetGetInstanceSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_instance_snapshot(XAmzTargetGetInstanceSnapshot.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_instance_snapshot(
        XAmzTargetGetInstanceSnapshot.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceSnapshotErrorBody](amazon_lightsail/errors/get_instance_snapshot_error.py)&#93;</code>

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
<summary><code>def get_instance_snapshots(x_amz_target: XAmzTargetGetInstanceSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.snapshots.get_instance_snapshots(XAmzTargetGetInstanceSnapshots.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceSnapshotsErrorBody
```

**Async**

```python
try:
    await async_client.snapshots.get_instance_snapshots(
        XAmzTargetGetInstanceSnapshots.LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceSnapshotsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetInstanceSnapshotsErrorBody](amazon_lightsail/errors/get_instance_snapshots_error.py)&#93;</code>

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
<summary><code>def allocate_static_ip2(x_amz_target: XAmzTargetAllocateStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.allocate_static_ip2(XAmzTargetAllocateStaticIp.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AllocateStaticIp2ErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.allocate_static_ip2(XAmzTargetAllocateStaticIp.LIGHTSAIL_20161128_ALLOCATE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AllocateStaticIp2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AllocateStaticIp2ErrorBody](amazon_lightsail/errors/allocate_static_ip2_error.py)&#93;</code>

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
<summary><code>def attach_static_ip(x_amz_target: XAmzTargetAmazonLightsailStaticIpsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.attach_static_ip(XAmzTargetAmazonLightsailStaticIpsApi.LIGHTSAIL_20161128_ATTACH_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachStaticIpErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.attach_static_ip(
        XAmzTargetAmazonLightsailStaticIpsApi.LIGHTSAIL_20161128_ATTACH_STATIC_IP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachStaticIpErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[AttachStaticIpErrorBody](amazon_lightsail/errors/attach_static_ip_error.py)&#93;</code>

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
<summary><code>def detach_static_ip(x_amz_target: XAmzTargetDetachStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.detach_static_ip(XAmzTargetDetachStaticIp.LIGHTSAIL_20161128_DETACH_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachStaticIpErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.detach_static_ip(XAmzTargetDetachStaticIp.LIGHTSAIL_20161128_DETACH_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachStaticIpErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[DetachStaticIpErrorBody](amazon_lightsail/errors/detach_static_ip_error.py)&#93;</code>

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
<summary><code>def get_static_ip(x_amz_target: XAmzTargetGetStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.get_static_ip(XAmzTargetGetStaticIp.LIGHTSAIL_20161128_GET_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStaticIpErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.get_static_ip(XAmzTargetGetStaticIp.LIGHTSAIL_20161128_GET_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStaticIpErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetStaticIpErrorBody](amazon_lightsail/errors/get_static_ip_error.py)&#93;</code>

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
<summary><code>def get_static_ips(x_amz_target: XAmzTargetGetStaticIpsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.get_static_ips(XAmzTargetGetStaticIps.LIGHTSAIL_20161128_GET_STATIC_IPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStaticIpsErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.get_static_ips(XAmzTargetGetStaticIps.LIGHTSAIL_20161128_GET_STATIC_IPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStaticIpsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[GetStaticIpsErrorBody](amazon_lightsail/errors/get_static_ips_error.py)&#93;</code>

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
<summary><code>def release_static_ip2(x_amz_target: XAmzTargetReleaseStaticIpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.static_ips.release_static_ip2(XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReleaseStaticIp2ErrorBody
```

**Async**

```python
try:
    await async_client.static_ips.release_static_ip2(XAmzTargetReleaseStaticIp.LIGHTSAIL_20161128_RELEASE_STATIC_IP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ReleaseStaticIp2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[ReleaseStaticIp2ErrorBody](amazon_lightsail/errors/release_static_ip2_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetAmazonLightsailTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.tag_resource(XAmzTargetAmazonLightsailTagsApi.LIGHTSAIL_20161128_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.tag_resource(XAmzTargetAmazonLightsailTagsApi.LIGHTSAIL_20161128_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_lightsail/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.untag_resource(XAmzTargetUntagResource.LIGHTSAIL_20161128_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.untag_resource(XAmzTargetUntagResource.LIGHTSAIL_20161128_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_lightsail/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_lightsail/errors/untag_resource_error.py)&#93;</code>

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

