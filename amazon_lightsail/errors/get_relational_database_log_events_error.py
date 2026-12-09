from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRelationalDatabaseLogEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRelationalDatabaseLogEventsError:
    def map(self, status_code: int, content: bytes) -> GetRelationalDatabaseLogEventsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_relational_database_log_events_error_mapper: Final[
    ErrorMapper[GetRelationalDatabaseLogEventsErrorBody]
] = _GetRelationalDatabaseLogEventsError()
