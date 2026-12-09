from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetResourceAccessForBucketErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetResourceAccessForBucketError:
    def map(self, status_code: int, content: bytes) -> SetResourceAccessForBucketErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_resource_access_for_bucket_error_mapper: Final[
    ErrorMapper[SetResourceAccessForBucketErrorBody]
] = _SetResourceAccessForBucketError()
