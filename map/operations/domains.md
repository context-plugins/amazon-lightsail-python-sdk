<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_lightsail/apis/domains.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.create_domain

- **Route**: `POST /#CreateDomain`
- **Auth**: `sigv4`
- **Signature**: `def create_domain(x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailDomainsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_domains_api.py` |
| `CreateDomainErrorBody` | `amazon_lightsail/errors/create_domain_error.py` |

### client.domains.create_domain_entry

- **Route**: `POST /#CreateDomainEntry`
- **Auth**: `sigv4`
- **Signature**: `def create_domain_entry(x_amz_target: XAmzTargetCreateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDomainEntryErrorBody]`
- **Error**: `CreateDomainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDomainEntryOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_domain_entry.py` |
| `CreateDomainEntryErrorBody` | `amazon_lightsail/errors/create_domain_entry_error.py` |

### client.domains.delete_domain

- **Route**: `POST /#DeleteDomain`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain(x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDomainOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_domain.py` |
| `DeleteDomainErrorBody` | `amazon_lightsail/errors/delete_domain_error.py` |

### client.domains.delete_domain_entry

- **Route**: `POST /#DeleteDomainEntry`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain_entry(x_amz_target: XAmzTargetDeleteDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDomainEntryErrorBody]`
- **Error**: `DeleteDomainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDomainEntryOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_domain_entry.py` |
| `DeleteDomainEntryErrorBody` | `amazon_lightsail/errors/delete_domain_entry_error.py` |

### client.domains.get_domain

- **Route**: `POST /#GetDomain`
- **Auth**: `sigv4`
- **Signature**: `def get_domain(x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDomainErrorBody]`
- **Error**: `GetDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDomainOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_domain.py` |
| `GetDomainErrorBody` | `amazon_lightsail/errors/get_domain_error.py` |

### client.domains.get_domains

- **Route**: `POST /#GetDomains`
- **Auth**: `sigv4`
- **Signature**: `def get_domains(x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDomainsErrorBody]`
- **Error**: `GetDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDomainsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_domains.py` |
| `GetDomainsErrorBody` | `amazon_lightsail/errors/get_domains_error.py` |

### client.domains.update_domain_entry

- **Route**: `POST /#UpdateDomainEntry`
- **Auth**: `sigv4`
- **Signature**: `def update_domain_entry(x_amz_target: XAmzTargetUpdateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDomainEntryErrorBody]`
- **Error**: `UpdateDomainEntryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDomainEntryOrStr` | `amazon_lightsail/models/enums/x_amz_target_update_domain_entry.py` |
| `UpdateDomainEntryErrorBody` | `amazon_lightsail/errors/update_domain_entry_error.py` |

