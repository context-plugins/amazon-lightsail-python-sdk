from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBucketMetricDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBucketMetricDataError:
    def map(self, status_code: int, content: bytes) -> GetBucketMetricDataErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_bucket_metric_data_error_mapper: Final[ErrorMapper[GetBucketMetricDataErrorBody]] = _GetBucketMetricDataError()
