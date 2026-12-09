from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLoadBalancerTlsCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLoadBalancerTlsCertificateError:
    def map(self, status_code: int, content: bytes) -> DeleteLoadBalancerTlsCertificateErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_load_balancer_tls_certificate_error_mapper: Final[
    ErrorMapper[DeleteLoadBalancerTlsCertificateErrorBody]
] = _DeleteLoadBalancerTlsCertificateError()
