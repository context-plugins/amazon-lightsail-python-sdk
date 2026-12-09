from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDistributionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDistributionError:
    def map(self, status_code: int, content: bytes) -> CreateDistributionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_distribution_error_mapper: Final[ErrorMapper[CreateDistributionErrorBody]] = _CreateDistributionError()
