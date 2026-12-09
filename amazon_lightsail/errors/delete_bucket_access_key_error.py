from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBucketAccessKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBucketAccessKeyError:
    def map(self, status_code: int, content: bytes) -> DeleteBucketAccessKeyErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_bucket_access_key_error_mapper: Final[
    ErrorMapper[DeleteBucketAccessKeyErrorBody]
] = _DeleteBucketAccessKeyError()
