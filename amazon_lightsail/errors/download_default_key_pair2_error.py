from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DownloadDefaultKeyPair2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DownloadDefaultKeyPair2Error:
    def map(self, status_code: int, content: bytes) -> DownloadDefaultKeyPair2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


download_default_key_pair2_error_mapper: Final[
    ErrorMapper[DownloadDefaultKeyPair2ErrorBody]
] = _DownloadDefaultKeyPair2Error()
