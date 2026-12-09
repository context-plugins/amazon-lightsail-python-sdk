from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CloseInstancePublicPorts2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CloseInstancePublicPorts2Error:
    def map(self, status_code: int, content: bytes) -> CloseInstancePublicPorts2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


close_instance_public_ports2_error_mapper: Final[
    ErrorMapper[CloseInstancePublicPorts2ErrorBody]
] = _CloseInstancePublicPorts2Error()
