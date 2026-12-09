from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBucketBundleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBucketBundleError:
    def map(self, status_code: int, content: bytes) -> UpdateBucketBundleErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_bucket_bundle_error_mapper: Final[ErrorMapper[UpdateBucketBundleErrorBody]] = _UpdateBucketBundleError()
