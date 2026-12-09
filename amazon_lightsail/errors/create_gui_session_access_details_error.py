from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGuiSessionAccessDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGuiSessionAccessDetailsError:
    def map(self, status_code: int, content: bytes) -> CreateGuiSessionAccessDetailsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_gui_session_access_details_error_mapper: Final[
    ErrorMapper[CreateGuiSessionAccessDetailsErrorBody]
] = _CreateGuiSessionAccessDetailsError()
