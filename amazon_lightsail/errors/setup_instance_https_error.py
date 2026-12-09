from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetupInstanceHttpsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetupInstanceHttpsError:
    def map(self, status_code: int, content: bytes) -> SetupInstanceHttpsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


setup_instance_https_error_mapper: Final[ErrorMapper[SetupInstanceHttpsErrorBody]] = _SetupInstanceHttpsError()
