from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCloudFormationStackRecordsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCloudFormationStackRecordsError:
    def map(self, status_code: int, content: bytes) -> GetCloudFormationStackRecordsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cloud_formation_stack_records_error_mapper: Final[
    ErrorMapper[GetCloudFormationStackRecordsErrorBody]
] = _GetCloudFormationStackRecordsError()
