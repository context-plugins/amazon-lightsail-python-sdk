from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContainerImagesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContainerImagesError:
    def map(self, status_code: int, content: bytes) -> GetContainerImagesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_container_images_error_mapper: Final[ErrorMapper[GetContainerImagesErrorBody]] = _GetContainerImagesError()
