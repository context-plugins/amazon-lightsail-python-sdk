from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDistributionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDistributionError:
    def map(self, status_code: int, content: bytes) -> UpdateDistributionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_distribution_error_mapper: Final[ErrorMapper[UpdateDistributionErrorBody]] = _UpdateDistributionError()
