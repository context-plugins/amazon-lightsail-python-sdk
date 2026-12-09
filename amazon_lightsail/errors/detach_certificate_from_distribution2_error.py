from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachCertificateFromDistribution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachCertificateFromDistribution2Error:
    def map(self, status_code: int, content: bytes) -> DetachCertificateFromDistribution2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_certificate_from_distribution2_error_mapper: Final[
    ErrorMapper[DetachCertificateFromDistribution2ErrorBody]
] = _DetachCertificateFromDistribution2Error()
