from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstancePortStatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstancePortStatesError:
    def map(self, status_code: int, content: bytes) -> GetInstancePortStatesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instance_port_states_error_mapper: Final[
    ErrorMapper[GetInstancePortStatesErrorBody]
] = _GetInstancePortStatesError()
