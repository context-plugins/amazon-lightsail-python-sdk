from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRelationalDatabaseMasterUserPasswordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRelationalDatabaseMasterUserPasswordError:
    def map(self, status_code: int, content: bytes) -> GetRelationalDatabaseMasterUserPasswordErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_relational_database_master_user_password_error_mapper: Final[
    ErrorMapper[GetRelationalDatabaseMasterUserPasswordErrorBody]
] = _GetRelationalDatabaseMasterUserPasswordError()
