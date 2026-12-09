<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContainerServices — operations

Accessor: `client.container_services` · Source: `amazon_lightsail/apis/container_services.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.container_services.create_container_service

- **Route**: `POST /#CreateContainerService`
- **Auth**: `sigv4`
- **Signature**: `def create_container_service(x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerServiceErrorBody]`
- **Error**: `CreateContainerServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailContainerServicesApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_container_services_api.py` |
| `CreateContainerServiceErrorBody` | `amazon_lightsail/errors/create_container_service_error.py` |

### client.container_services.create_container_service_deployment

- **Route**: `POST /#CreateContainerServiceDeployment`
- **Auth**: `sigv4`
- **Signature**: `def create_container_service_deployment(x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerServiceDeploymentErrorBody]`
- **Error**: `CreateContainerServiceDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateContainerServiceDeploymentOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_container_service_deployment.py` |
| `CreateContainerServiceDeploymentErrorBody` | `amazon_lightsail/errors/create_container_service_deployment_error.py` |

### client.container_services.create_container_service_registry_login

- **Route**: `POST /#CreateContainerServiceRegistryLogin`
- **Auth**: `sigv4`
- **Signature**: `def create_container_service_registry_login(x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerServiceRegistryLoginErrorBody]`
- **Error**: `CreateContainerServiceRegistryLoginErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateContainerServiceRegistryLoginOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_container_service_registry_login.py` |
| `CreateContainerServiceRegistryLoginErrorBody` | `amazon_lightsail/errors/create_container_service_registry_login_error.py` |

### client.container_services.delete_container_image

- **Route**: `POST /#DeleteContainerImage`
- **Auth**: `sigv4`
- **Signature**: `def delete_container_image(x_amz_target: XAmzTargetDeleteContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContainerImageErrorBody]`
- **Error**: `DeleteContainerImageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContainerImageOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_container_image.py` |
| `DeleteContainerImageErrorBody` | `amazon_lightsail/errors/delete_container_image_error.py` |

### client.container_services.delete_container_service

- **Route**: `POST /#DeleteContainerService`
- **Auth**: `sigv4`
- **Signature**: `def delete_container_service(x_amz_target: XAmzTargetDeleteContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContainerServiceErrorBody]`
- **Error**: `DeleteContainerServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContainerServiceOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_container_service.py` |
| `DeleteContainerServiceErrorBody` | `amazon_lightsail/errors/delete_container_service_error.py` |

### client.container_services.get_container_api_metadata

- **Route**: `POST /#GetContainerAPIMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_container_api_metadata(x_amz_target: XAmzTargetGetContainerApiMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerApiMetadataErrorBody]`
- **Error**: `GetContainerApiMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerApiMetadataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_api_metadata.py` |
| `GetContainerApiMetadataErrorBody` | `amazon_lightsail/errors/get_container_api_metadata_error.py` |

### client.container_services.get_container_images

- **Route**: `POST /#GetContainerImages`
- **Auth**: `sigv4`
- **Signature**: `def get_container_images(x_amz_target: XAmzTargetGetContainerImagesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerImagesErrorBody]`
- **Error**: `GetContainerImagesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerImagesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_images.py` |
| `GetContainerImagesErrorBody` | `amazon_lightsail/errors/get_container_images_error.py` |

### client.container_services.get_container_log

- **Route**: `POST /#GetContainerLog`
- **Auth**: `sigv4`
- **Signature**: `def get_container_log(x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerLogErrorBody]`
- **Error**: `GetContainerLogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerLogOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_log.py` |
| `GetContainerLogErrorBody` | `amazon_lightsail/errors/get_container_log_error.py` |

### client.container_services.get_container_service_deployments

- **Route**: `POST /#GetContainerServiceDeployments`
- **Auth**: `sigv4`
- **Signature**: `def get_container_service_deployments(x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerServiceDeploymentsErrorBody]`
- **Error**: `GetContainerServiceDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerServiceDeploymentsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_service_deployments.py` |
| `GetContainerServiceDeploymentsErrorBody` | `amazon_lightsail/errors/get_container_service_deployments_error.py` |

### client.container_services.get_container_service_metric_data

- **Route**: `POST /#GetContainerServiceMetricData`
- **Auth**: `sigv4`
- **Signature**: `def get_container_service_metric_data(x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerServiceMetricDataErrorBody]`
- **Error**: `GetContainerServiceMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerServiceMetricDataOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_service_metric_data.py` |
| `GetContainerServiceMetricDataErrorBody` | `amazon_lightsail/errors/get_container_service_metric_data_error.py` |

### client.container_services.get_container_service_powers

- **Route**: `POST /#GetContainerServicePowers`
- **Auth**: `sigv4`
- **Signature**: `def get_container_service_powers(x_amz_target: XAmzTargetGetContainerServicePowersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerServicePowersErrorBody]`
- **Error**: `GetContainerServicePowersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerServicePowersOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_service_powers.py` |
| `GetContainerServicePowersErrorBody` | `amazon_lightsail/errors/get_container_service_powers_error.py` |

### client.container_services.get_container_services

- **Route**: `POST /#GetContainerServices`
- **Auth**: `sigv4`
- **Signature**: `def get_container_services(x_amz_target: XAmzTargetGetContainerServicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContainerServicesErrorBody]`
- **Error**: `GetContainerServicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContainerServicesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_container_services.py` |
| `GetContainerServicesErrorBody` | `amazon_lightsail/errors/get_container_services_error.py` |

### client.container_services.register_container_image

- **Route**: `POST /#RegisterContainerImage`
- **Auth**: `sigv4`
- **Signature**: `def register_container_image(x_amz_target: XAmzTargetRegisterContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterContainerImageErrorBody]`
- **Error**: `RegisterContainerImageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterContainerImageOrStr` | `amazon_lightsail/models/enums/x_amz_target_register_container_image.py` |
| `RegisterContainerImageErrorBody` | `amazon_lightsail/errors/register_container_image_error.py` |

### client.container_services.update_container_service

- **Route**: `POST /#UpdateContainerService`
- **Auth**: `sigv4`
- **Signature**: `def update_container_service(x_amz_target: XAmzTargetUpdateContainerServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerServiceErrorBody]`
- **Error**: `UpdateContainerServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerServiceOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_container_service.py` |
| `UpdateContainerServiceErrorBody` | `amazon_lightsail/errors/update_container_service_error.py` |

