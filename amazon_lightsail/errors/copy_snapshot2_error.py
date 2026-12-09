from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CopySnapshot2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CopySnapshot2Error:
    def map(self, status_code: int, content: bytes) -> CopySnapshot2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


copy_snapshot2_error_mapper: Final[ErrorMapper[CopySnapshot2ErrorBody]] = _CopySnapshot2Error()
