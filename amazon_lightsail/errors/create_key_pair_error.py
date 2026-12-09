from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateKeyPairErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateKeyPairError:
    def map(self, status_code: int, content: bytes) -> CreateKeyPairErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_key_pair_error_mapper: Final[ErrorMapper[CreateKeyPairErrorBody]] = _CreateKeyPairError()
