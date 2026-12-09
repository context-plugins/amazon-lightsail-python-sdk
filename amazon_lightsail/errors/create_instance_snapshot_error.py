from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstanceSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstanceSnapshotError:
    def map(self, status_code: int, content: bytes) -> CreateInstanceSnapshotErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instance_snapshot_error_mapper: Final[
    ErrorMapper[CreateInstanceSnapshotErrorBody]
] = _CreateInstanceSnapshotError()
