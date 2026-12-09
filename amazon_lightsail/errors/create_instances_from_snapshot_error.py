from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstancesFromSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstancesFromSnapshotError:
    def map(self, status_code: int, content: bytes) -> CreateInstancesFromSnapshotErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instances_from_snapshot_error_mapper: Final[
    ErrorMapper[CreateInstancesFromSnapshotErrorBody]
] = _CreateInstancesFromSnapshotError()
