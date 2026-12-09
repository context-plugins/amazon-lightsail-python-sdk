<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactMethods — operations

Accessor: `client.contact_methods` · Source: `amazon_lightsail/apis/contact_methods.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_methods.create_contact_method

- **Route**: `POST /#CreateContactMethod`
- **Auth**: `sigv4`
- **Signature**: `def create_contact_method(x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContactMethodErrorBody]`
- **Error**: `CreateContactMethodErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailContactMethodsApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_contact_methods_api.py` |
| `CreateContactMethodErrorBody` | `amazon_lightsail/errors/create_contact_method_error.py` |

### client.contact_methods.delete_contact_method

- **Route**: `POST /#DeleteContactMethod`
- **Auth**: `sigv4`
- **Signature**: `def delete_contact_method(x_amz_target: XAmzTargetDeleteContactMethodOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContactMethodErrorBody]`
- **Error**: `DeleteContactMethodErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContactMethodOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_contact_method.py` |
| `DeleteContactMethodErrorBody` | `amazon_lightsail/errors/delete_contact_method_error.py` |

### client.contact_methods.get_contact_methods

- **Route**: `POST /#GetContactMethods`
- **Auth**: `sigv4`
- **Signature**: `def get_contact_methods(x_amz_target: XAmzTargetGetContactMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContactMethodsErrorBody]`
- **Error**: `GetContactMethodsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContactMethodsOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_contact_methods.py` |
| `GetContactMethodsErrorBody` | `amazon_lightsail/errors/get_contact_methods_error.py` |

### client.contact_methods.send_contact_method_verification

- **Route**: `POST /#SendContactMethodVerification`
- **Auth**: `sigv4`
- **Signature**: `def send_contact_method_verification(x_amz_target: XAmzTargetSendContactMethodVerificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendContactMethodVerificationErrorBody]`
- **Error**: `SendContactMethodVerificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSendContactMethodVerificationOrStr` | `amazon_lightsail/models/enums/x_amz_target_send_contact_method_verification.py` |
| `SendContactMethodVerificationErrorBody` | `amazon_lightsail/errors/send_contact_method_verification_error.py` |

