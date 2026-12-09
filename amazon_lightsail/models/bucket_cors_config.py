from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_cors_rule import BucketCorsRule, BucketCorsRuleDict


class BucketCorsConfig(SdkBaseModel):
    rules: Optional[list[BucketCorsRule]] = UNSET
    """A set of origins and methods (cross-origin access that you want to allow). You can add up to 20 rules to the
    configuration. The total size is limited to 64 KB."""


class BucketCorsConfigDict(TypedDict):
    rules: NotRequired[list[BucketCorsRuleDict]]
