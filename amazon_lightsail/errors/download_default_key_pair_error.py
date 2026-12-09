from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DownloadDefaultKeyPairErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DownloadDefaultKeyPairError:
    def map(self, status_code: int, content: bytes) -> DownloadDefaultKeyPairErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


download_default_key_pair_error_mapper: Final[
    ErrorMapper[DownloadDefaultKeyPairErrorBody]
] = _DownloadDefaultKeyPairError()
