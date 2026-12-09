from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReleaseStaticIp2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReleaseStaticIp2Error:
    def map(self, status_code: int, content: bytes) -> ReleaseStaticIp2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


release_static_ip2_error_mapper: Final[ErrorMapper[ReleaseStaticIp2ErrorBody]] = _ReleaseStaticIp2Error()
