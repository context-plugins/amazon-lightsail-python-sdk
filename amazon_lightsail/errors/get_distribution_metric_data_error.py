from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDistributionMetricDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDistributionMetricDataError:
    def map(self, status_code: int, content: bytes) -> GetDistributionMetricDataErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_distribution_metric_data_error_mapper: Final[
    ErrorMapper[GetDistributionMetricDataErrorBody]
] = _GetDistributionMetricDataError()
