from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBucketBundlesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBucketBundlesError:
    def map(self, status_code: int, content: bytes) -> GetBucketBundlesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_bucket_bundles_error_mapper: Final[ErrorMapper[GetBucketBundlesErrorBody]] = _GetBucketBundlesError()
