from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateInstanceMetadataOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateInstanceMetadataOptionsError:
    def map(self, status_code: int, content: bytes) -> UpdateInstanceMetadataOptionsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_instance_metadata_options_error_mapper: Final[
    ErrorMapper[UpdateInstanceMetadataOptionsErrorBody]
] = _UpdateInstanceMetadataOptionsError()
