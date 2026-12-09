from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetStaticIpsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetStaticIpsError:
    def map(self, status_code: int, content: bytes) -> GetStaticIpsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_static_ips_error_mapper: Final[ErrorMapper[GetStaticIpsErrorBody]] = _GetStaticIpsError()
