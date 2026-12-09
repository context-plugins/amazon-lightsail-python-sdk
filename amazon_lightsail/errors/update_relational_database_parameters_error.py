from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRelationalDatabaseParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRelationalDatabaseParametersError:
    def map(self, status_code: int, content: bytes) -> UpdateRelationalDatabaseParametersErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_relational_database_parameters_error_mapper: Final[
    ErrorMapper[UpdateRelationalDatabaseParametersErrorBody]
] = _UpdateRelationalDatabaseParametersError()
