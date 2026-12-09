<!-- Generated file — do not edit; regenerated with the SDK. -->

# Certificates — operations

Accessor: `client.certificates` · Source: `amazon_lightsail/apis/certificates.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificates.attach_certificate_to_distribution

- **Route**: `POST /#AttachCertificateToDistribution`
- **Auth**: `sigv4`
- **Signature**: `def attach_certificate_to_distribution(x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachCertificateToDistributionErrorBody]`
- **Error**: `AttachCertificateToDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonLightsailCertificatesApiOrStr` | `amazon_lightsail/models/enums/x_amz_target_amazon_lightsail_certificates_api.py` |
| `AttachCertificateToDistributionErrorBody` | `amazon_lightsail/errors/attach_certificate_to_distribution_error.py` |

### client.certificates.attach_load_balancer_tls_certificate

- **Route**: `POST /#AttachLoadBalancerTlsCertificate`
- **Auth**: `sigv4`
- **Signature**: `def attach_load_balancer_tls_certificate(x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachLoadBalancerTlsCertificateErrorBody]`
- **Error**: `AttachLoadBalancerTlsCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAttachLoadBalancerTlsCertificateOrStr` | `amazon_lightsail/models/enums/x_amz_target_attach_load_balancer_tls_certificate.py` |
| `AttachLoadBalancerTlsCertificateErrorBody` | `amazon_lightsail/errors/attach_load_balancer_tls_certificate_error.py` |

### client.certificates.create_certificate

- **Route**: `POST /#CreateCertificate`
- **Auth**: `sigv4`
- **Signature**: `def create_certificate(x_amz_target: XAmzTargetCreateCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCertificateErrorBody]`
- **Error**: `CreateCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCertificateOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_certificate.py` |
| `CreateCertificateErrorBody` | `amazon_lightsail/errors/create_certificate_error.py` |

### client.certificates.create_load_balancer_tls_certificate

- **Route**: `POST /#CreateLoadBalancerTlsCertificate`
- **Auth**: `sigv4`
- **Signature**: `def create_load_balancer_tls_certificate(x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoadBalancerTlsCertificateErrorBody]`
- **Error**: `CreateLoadBalancerTlsCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLoadBalancerTlsCertificateOrStr` | `amazon_lightsail/models/enums/x_amz_target_create_load_balancer_tls_certificate.py` |
| `CreateLoadBalancerTlsCertificateErrorBody` | `amazon_lightsail/errors/create_load_balancer_tls_certificate_error.py` |

### client.certificates.delete_certificate

- **Route**: `POST /#DeleteCertificate`
- **Auth**: `sigv4`
- **Signature**: `def delete_certificate(x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCertificateErrorBody]`
- **Error**: `DeleteCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCertificateOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_certificate.py` |
| `DeleteCertificateErrorBody` | `amazon_lightsail/errors/delete_certificate_error.py` |

### client.certificates.delete_load_balancer_tls_certificate

- **Route**: `POST /#DeleteLoadBalancerTlsCertificate`
- **Auth**: `sigv4`
- **Signature**: `def delete_load_balancer_tls_certificate(x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoadBalancerTlsCertificateErrorBody]`
- **Error**: `DeleteLoadBalancerTlsCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLoadBalancerTlsCertificateOrStr` | `amazon_lightsail/models/enums/x_amz_target_delete_load_balancer_tls_certificate.py` |
| `DeleteLoadBalancerTlsCertificateErrorBody` | `amazon_lightsail/errors/delete_load_balancer_tls_certificate_error.py` |

### client.certificates.detach_certificate_from_distribution

- **Route**: `POST /#DetachCertificateFromDistribution`
- **Auth**: `sigv4`
- **Signature**: `def detach_certificate_from_distribution(x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachCertificateFromDistributionErrorBody]`
- **Error**: `DetachCertificateFromDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachCertificateFromDistributionOrStr` | `amazon_lightsail/models/enums/x_amz_target_detach_certificate_from_distribution.py` |
| `DetachCertificateFromDistributionErrorBody` | `amazon_lightsail/errors/detach_certificate_from_distribution_error.py` |

### client.certificates.get_certificates

- **Route**: `POST /#GetCertificates`
- **Auth**: `sigv4`
- **Signature**: `def get_certificates(x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCertificatesErrorBody]`
- **Error**: `GetCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCertificatesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_certificates.py` |
| `GetCertificatesErrorBody` | `amazon_lightsail/errors/get_certificates_error.py` |

### client.certificates.get_load_balancer_tls_certificates

- **Route**: `POST /#GetLoadBalancerTlsCertificates`
- **Auth**: `sigv4`
- **Signature**: `def get_load_balancer_tls_certificates(x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoadBalancerTlsCertificatesErrorBody]`
- **Error**: `GetLoadBalancerTlsCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, 428, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoadBalancerTlsCertificatesOrStr` | `amazon_lightsail/models/enums/x_amz_target_get_load_balancer_tls_certificates.py` |
| `GetLoadBalancerTlsCertificatesErrorBody` | `amazon_lightsail/errors/get_load_balancer_tls_certificates_error.py` |

