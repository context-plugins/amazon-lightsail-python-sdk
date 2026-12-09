from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachCertificateToDistribution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachCertificateToDistribution2Error:
    def map(self, status_code: int, content: bytes) -> AttachCertificateToDistribution2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_certificate_to_distribution2_error_mapper: Final[
    ErrorMapper[AttachCertificateToDistribution2ErrorBody]
] = _AttachCertificateToDistribution2Error()
