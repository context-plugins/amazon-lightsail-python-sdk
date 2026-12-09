from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpenInstancePublicPorts2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpenInstancePublicPorts2Error:
    def map(self, status_code: int, content: bytes) -> OpenInstancePublicPorts2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


open_instance_public_ports2_error_mapper: Final[
    ErrorMapper[OpenInstancePublicPorts2ErrorBody]
] = _OpenInstancePublicPorts2Error()
