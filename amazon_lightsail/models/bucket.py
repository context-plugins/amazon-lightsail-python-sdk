from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_rules import AccessRules, AccessRulesDict
from .bucket_access_log_config import BucketAccessLogConfig, BucketAccessLogConfigDict
from .bucket_cors_config import BucketCorsConfig, BucketCorsConfigDict
from .bucket_state import BucketState, BucketStateDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .resource_receiving_access import ResourceReceivingAccess, ResourceReceivingAccessDict
from .tag_model import TagModel, TagModelDict


class Bucket(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type of the bucket."""

    access_rules: Optional[AccessRules] = Field(default=UNSET, alias="accessRules")
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the bucket."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID of the bundle currently applied to the bucket. A bucket bundle specifies the monthly cost, storage space,
    and data transfer quota for a bucket. Use the UpdateBucketBundle action to change the bundle of a bucket."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the distribution was created."""

    url: Optional[str] = UNSET
    """The URL of the bucket."""

    location: Optional[ResourceLocation] = UNSET
    name: Optional[str] = UNSET
    """The name of the bucket."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code for a bucket. Include this code in your email to support when you have questions about a
    Lightsail bucket. This code enables our support team to look up your Lightsail information more easily."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the bucket. For more information, see Tags in Amazon Lightsail in the Amazon
    Lightsail Developer Guide."""

    object_versioning: Optional[str] = Field(default=UNSET, alias="objectVersioning")
    """Indicates whether object versioning is enabled for the bucket. The following options can be configured: Enabled -
    Object versioning is enabled. Suspended - Object versioning was previously enabled but is currently suspended.
    Existing object versions are retained. NeverEnabled - Object versioning has never been enabled."""

    able_to_update_bundle: Optional[bool] = Field(default=UNSET, alias="ableToUpdateBundle")
    """Indicates whether the bundle that is currently applied to a bucket can be changed to another bundle. You can
    update a bucket's bundle only one time within a monthly Amazon Web Services billing cycle. Use the
    UpdateBucketBundle action to change a bucket's bundle."""

    readonly_access_accounts: Optional[list[str]] = Field(default=UNSET, alias="readonlyAccessAccounts")
    """An array of strings that specify the Amazon Web Services account IDs that have read-only access to the bucket."""

    resources_receiving_access: Optional[list[ResourceReceivingAccess]] = Field(
        default=UNSET, alias="resourcesReceivingAccess"
    )
    """An array of objects that describe Lightsail instances that have access to the bucket. Use the
    SetResourceAccessForBucket action to update the instances that have access to a bucket."""

    state: Optional[BucketState] = UNSET
    access_log_config: Optional[BucketAccessLogConfig] = Field(default=UNSET, alias="accessLogConfig")
    cors: Optional[BucketCorsConfig] = UNSET


class BucketDict(TypedDict):
    resource_type: NotRequired[str]
    access_rules: NotRequired[AccessRulesDict]
    arn: NotRequired[str]
    bundle_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    url: NotRequired[str]
    location: NotRequired[ResourceLocationDict]
    name: NotRequired[str]
    support_code: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    object_versioning: NotRequired[str]
    able_to_update_bundle: NotRequired[bool]
    readonly_access_accounts: NotRequired[list[str]]
    resources_receiving_access: NotRequired[list[ResourceReceivingAccessDict]]
    state: NotRequired[BucketStateDict]
    access_log_config: NotRequired[BucketAccessLogConfigDict]
    cors: NotRequired[BucketCorsConfigDict]
