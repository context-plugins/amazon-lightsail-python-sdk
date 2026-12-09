from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableAddOnErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableAddOnError:
    def map(self, status_code: int, content: bytes) -> EnableAddOnErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_add_on_error_mapper: Final[ErrorMapper[EnableAddOnErrorBody]] = _EnableAddOnError()
