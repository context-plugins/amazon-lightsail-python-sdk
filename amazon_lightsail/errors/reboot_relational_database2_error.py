from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootRelationalDatabase2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootRelationalDatabase2Error:
    def map(self, status_code: int, content: bytes) -> RebootRelationalDatabase2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_relational_database2_error_mapper: Final[
    ErrorMapper[RebootRelationalDatabase2ErrorBody]
] = _RebootRelationalDatabase2Error()
