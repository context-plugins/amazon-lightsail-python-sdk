from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartGuiSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartGuiSessionError:
    def map(self, status_code: int, content: bytes) -> StartGuiSessionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_gui_session_error_mapper: Final[ErrorMapper[StartGuiSessionErrorBody]] = _StartGuiSessionError()
