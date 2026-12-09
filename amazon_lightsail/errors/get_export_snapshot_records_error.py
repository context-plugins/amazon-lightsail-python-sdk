from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetExportSnapshotRecordsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetExportSnapshotRecordsError:
    def map(self, status_code: int, content: bytes) -> GetExportSnapshotRecordsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_export_snapshot_records_error_mapper: Final[
    ErrorMapper[GetExportSnapshotRecordsErrorBody]
] = _GetExportSnapshotRecordsError()
