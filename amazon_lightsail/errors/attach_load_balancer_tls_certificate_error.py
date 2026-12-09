from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachLoadBalancerTlsCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachLoadBalancerTlsCertificateError:
    def map(self, status_code: int, content: bytes) -> AttachLoadBalancerTlsCertificateErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_load_balancer_tls_certificate_error_mapper: Final[
    ErrorMapper[AttachLoadBalancerTlsCertificateErrorBody]
] = _AttachLoadBalancerTlsCertificateError()
