from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetProfileError:
    def map(self, status_code: int, content: bytes) -> GetProfileErrorBody:
        match status_code:
            case 400 | 401 | 403 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_profile_error_mapper: Final[ErrorMapper[GetProfileErrorBody]] = _GetProfileError()
