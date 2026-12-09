from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstancesFromSnapshot2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstancesFromSnapshot2Error:
    def map(self, status_code: int, content: bytes) -> CreateInstancesFromSnapshot2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instances_from_snapshot2_error_mapper: Final[
    ErrorMapper[CreateInstancesFromSnapshot2ErrorBody]
] = _CreateInstancesFromSnapshot2Error()
