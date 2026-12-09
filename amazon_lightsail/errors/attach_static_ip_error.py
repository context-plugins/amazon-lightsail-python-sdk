from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachStaticIpErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachStaticIpError:
    def map(self, status_code: int, content: bytes) -> AttachStaticIpErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_static_ip_error_mapper: Final[ErrorMapper[AttachStaticIpErrorBody]] = _AttachStaticIpError()
