from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportKeyPairErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportKeyPairError:
    def map(self, status_code: int, content: bytes) -> ImportKeyPairErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_key_pair_error_mapper: Final[ErrorMapper[ImportKeyPairErrorBody]] = _ImportKeyPairError()
