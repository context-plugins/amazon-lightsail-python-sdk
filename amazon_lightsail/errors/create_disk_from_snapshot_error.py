from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDiskFromSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDiskFromSnapshotError:
    def map(self, status_code: int, content: bytes) -> CreateDiskFromSnapshotErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_disk_from_snapshot_error_mapper: Final[
    ErrorMapper[CreateDiskFromSnapshotErrorBody]
] = _CreateDiskFromSnapshotError()
