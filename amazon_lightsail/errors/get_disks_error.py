from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDisksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDisksError:
    def map(self, status_code: int, content: bytes) -> GetDisksErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_disks_error_mapper: Final[ErrorMapper[GetDisksErrorBody]] = _GetDisksError()
