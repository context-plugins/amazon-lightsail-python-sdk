from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnpeerVpc2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnpeerVpc2Error:
    def map(self, status_code: int, content: bytes) -> UnpeerVpc2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unpeer_vpc2_error_mapper: Final[ErrorMapper[UnpeerVpc2ErrorBody]] = _UnpeerVpc2Error()
