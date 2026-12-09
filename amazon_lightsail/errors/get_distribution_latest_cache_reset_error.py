from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDistributionLatestCacheResetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDistributionLatestCacheResetError:
    def map(self, status_code: int, content: bytes) -> GetDistributionLatestCacheResetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_distribution_latest_cache_reset_error_mapper: Final[
    ErrorMapper[GetDistributionLatestCacheResetErrorBody]
] = _GetDistributionLatestCacheResetError()
