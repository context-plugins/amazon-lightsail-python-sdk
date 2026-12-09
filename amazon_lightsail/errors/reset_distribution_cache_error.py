from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResetDistributionCacheErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResetDistributionCacheError:
    def map(self, status_code: int, content: bytes) -> ResetDistributionCacheErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reset_distribution_cache_error_mapper: Final[
    ErrorMapper[ResetDistributionCacheErrorBody]
] = _ResetDistributionCacheError()
