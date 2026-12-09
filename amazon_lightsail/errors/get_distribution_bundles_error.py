from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDistributionBundlesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDistributionBundlesError:
    def map(self, status_code: int, content: bytes) -> GetDistributionBundlesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_distribution_bundles_error_mapper: Final[
    ErrorMapper[GetDistributionBundlesErrorBody]
] = _GetDistributionBundlesError()
