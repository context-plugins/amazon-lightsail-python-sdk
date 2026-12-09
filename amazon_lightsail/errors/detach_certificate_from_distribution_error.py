from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachCertificateFromDistributionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachCertificateFromDistributionError:
    def map(self, status_code: int, content: bytes) -> DetachCertificateFromDistributionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_certificate_from_distribution_error_mapper: Final[
    ErrorMapper[DetachCertificateFromDistributionErrorBody]
] = _DetachCertificateFromDistributionError()
