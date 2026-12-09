from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterContainerImageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterContainerImageError:
    def map(self, status_code: int, content: bytes) -> RegisterContainerImageErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_container_image_error_mapper: Final[
    ErrorMapper[RegisterContainerImageErrorBody]
] = _RegisterContainerImageError()
