from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_rules import AccessRules, AccessRulesDict
from .bucket_access_log_config import BucketAccessLogConfig, BucketAccessLogConfigDict
from .bucket_cors_config import BucketCorsConfig, BucketCorsConfigDict


class UpdateBucketRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket to update."""

    access_rules: Optional[AccessRules] = Field(default=UNSET, alias="accessRules")
    versioning: Optional[str] = UNSET
    """Specifies whether to enable or suspend versioning of objects in the bucket. The following options can be
    specified: Enabled - Enables versioning of objects in the specified bucket. Suspended - Suspends versioning of
    objects in the specified bucket. Existing object versions are retained."""

    readonly_access_accounts: Optional[list[str]] = Field(default=UNSET, alias="readonlyAccessAccounts")
    """An array of strings to specify the Amazon Web Services account IDs that can access the bucket. You can give a
    maximum of 10 Amazon Web Services accounts access to a bucket."""

    access_log_config: Optional[BucketAccessLogConfig] = Field(default=UNSET, alias="accessLogConfig")
    cors: Optional[BucketCorsConfig] = UNSET


class UpdateBucketRequestDict(TypedDict):
    bucket_name: str
    access_rules: NotRequired[AccessRulesDict]
    versioning: NotRequired[str]
    readonly_access_accounts: NotRequired[list[str]]
    access_log_config: NotRequired[BucketAccessLogConfigDict]
    cors: NotRequired[BucketCorsConfigDict]
