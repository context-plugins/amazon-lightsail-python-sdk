from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContainerApiMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContainerApiMetadataError:
    def map(self, status_code: int, content: bytes) -> GetContainerApiMetadataErrorBody:
        match status_code:
            case 401 | 403 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_container_api_metadata_error_mapper: Final[
    ErrorMapper[GetContainerApiMetadataErrorBody]
] = _GetContainerApiMetadataError()
