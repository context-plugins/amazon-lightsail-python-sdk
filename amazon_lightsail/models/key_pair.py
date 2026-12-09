from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_amazon_lightsail_keypairs_api import ResourceTypeAmazonLightsailKeypairsApiOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class KeyPair(SdkBaseModel):
    name: Optional[str] = UNSET
    """The friendly name of the SSH key pair."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the key pair
    (arn:aws:lightsail:us-east-2:123456789101:KeyPair/05859e3d-331d-48ba-9034-12345EXAMPLE)."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the key pair was created (1479816991.349)."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeAmazonLightsailKeypairsApiOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type (usually KeyPair)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    fingerprint: Optional[str] = UNSET
    """The RSA fingerprint of the key pair."""


class KeyPairDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeAmazonLightsailKeypairsApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    fingerprint: NotRequired[str]
