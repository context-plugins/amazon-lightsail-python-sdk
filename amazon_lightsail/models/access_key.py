from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_key_last_used import AccessKeyLastUsed, AccessKeyLastUsedDict
from .enums.status_amazon_lightsail_buckets_api import StatusAmazonLightsailBucketsApiOrStr


class AccessKey(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="accessKeyId")
    """The ID of the access key."""

    secret_access_key: Optional[str] = Field(default=UNSET, alias="secretAccessKey")
    """The secret access key used to sign requests. You should store the secret access key in a safe location. We
    recommend that you delete the access key if the secret access key is compromised."""

    status: Optional[StatusAmazonLightsailBucketsApiOrStr] = UNSET
    """The status of the access key. A status of Active means that the key is valid, while Inactive means it is not."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the access key was created."""

    last_used: Optional[AccessKeyLastUsed] = Field(default=UNSET, alias="lastUsed")


class AccessKeyDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_access_key: NotRequired[str]
    status: NotRequired[StatusAmazonLightsailBucketsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_used: NotRequired[AccessKeyLastUsedDict]
