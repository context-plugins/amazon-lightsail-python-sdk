from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDistributionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDistributionError:
    def map(self, status_code: int, content: bytes) -> DeleteDistributionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_distribution_error_mapper: Final[ErrorMapper[DeleteDistributionErrorBody]] = _DeleteDistributionError()
