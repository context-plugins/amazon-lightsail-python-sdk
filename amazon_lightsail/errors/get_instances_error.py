from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstancesError:
    def map(self, status_code: int, content: bytes) -> GetInstancesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instances_error_mapper: Final[ErrorMapper[GetInstancesErrorBody]] = _GetInstancesError()
