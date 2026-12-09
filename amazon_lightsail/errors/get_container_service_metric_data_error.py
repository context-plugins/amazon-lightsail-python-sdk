from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContainerServiceMetricDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContainerServiceMetricDataError:
    def map(self, status_code: int, content: bytes) -> GetContainerServiceMetricDataErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_container_service_metric_data_error_mapper: Final[
    ErrorMapper[GetContainerServiceMetricDataErrorBody]
] = _GetContainerServiceMetricDataError()
