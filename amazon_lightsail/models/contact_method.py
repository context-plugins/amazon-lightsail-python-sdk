from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.protocol import ProtocolOrStr
from .enums.resource_type_amazon_lightsail_contact_methods_api import ResourceTypeAmazonLightsailContactMethodsApiOrStr
from .enums.status_amazon_lightsail_contact_methods_api import StatusAmazonLightsailContactMethodsApiOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class ContactMethod(SdkBaseModel):
    contact_endpoint: Optional[str] = Field(default=UNSET, alias="contactEndpoint")
    """The destination of the contact method, such as an email address or a mobile phone number."""

    status: Optional[StatusAmazonLightsailContactMethodsApiOrStr] = UNSET
    """The current status of the contact method. A contact method has the following possible status: PendingVerification
    - The contact method has not yet been verified, and the verification has not yet expired. Valid - The contact method
    has been verified. InValid - An attempt was made to verify the contact method, but the verification has expired."""

    protocol: Optional[ProtocolOrStr] = UNSET
    """The protocol of the contact method, such as email or SMS (text messaging)."""

    name: Optional[str] = UNSET
    """The name of the contact method."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the contact method."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the contact method was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeAmazonLightsailContactMethodsApiOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The Lightsail resource type of the contact method."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail contact
    method. This code enables our support team to look up your Lightsail information more easily."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""


class ContactMethodDict(TypedDict):
    contact_endpoint: NotRequired[str]
    status: NotRequired[StatusAmazonLightsailContactMethodsApiOrStr]
    protocol: NotRequired[ProtocolOrStr]
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeAmazonLightsailContactMethodsApiOrStr]
    support_code: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
