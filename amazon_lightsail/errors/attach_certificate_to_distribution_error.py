from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachCertificateToDistributionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachCertificateToDistributionError:
    def map(self, status_code: int, content: bytes) -> AttachCertificateToDistributionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_certificate_to_distribution_error_mapper: Final[
    ErrorMapper[AttachCertificateToDistributionErrorBody]
] = _AttachCertificateToDistributionError()
