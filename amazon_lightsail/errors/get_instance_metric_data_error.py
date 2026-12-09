from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstanceMetricDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstanceMetricDataError:
    def map(self, status_code: int, content: bytes) -> GetInstanceMetricDataErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instance_metric_data_error_mapper: Final[
    ErrorMapper[GetInstanceMetricDataErrorBody]
] = _GetInstanceMetricDataError()
