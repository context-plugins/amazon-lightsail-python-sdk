from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRelationalDatabaseSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRelationalDatabaseSnapshotError:
    def map(self, status_code: int, content: bytes) -> DeleteRelationalDatabaseSnapshotErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_relational_database_snapshot_error_mapper: Final[
    ErrorMapper[DeleteRelationalDatabaseSnapshotErrorBody]
] = _DeleteRelationalDatabaseSnapshotError()
