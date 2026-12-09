from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartInstanceError:
    def map(self, status_code: int, content: bytes) -> StartInstanceErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_instance_error_mapper: Final[ErrorMapper[StartInstanceErrorBody]] = _StartInstanceError()
