from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReleaseStaticIpErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReleaseStaticIpError:
    def map(self, status_code: int, content: bytes) -> ReleaseStaticIpErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


release_static_ip_error_mapper: Final[ErrorMapper[ReleaseStaticIpErrorBody]] = _ReleaseStaticIpError()
