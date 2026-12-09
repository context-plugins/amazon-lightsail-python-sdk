from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableAddOnErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableAddOnError:
    def map(self, status_code: int, content: bytes) -> DisableAddOnErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_add_on_error_mapper: Final[ErrorMapper[DisableAddOnErrorBody]] = _DisableAddOnError()
