from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_create_contact_method_request import ProtocolCreateContactMethodRequestOrStr
from .tag_model import TagModel, TagModelDict


class CreateContactMethodRequest(SdkBaseModel):
    protocol: ProtocolCreateContactMethodRequestOrStr
    """The protocol of the contact method, such as Email or SMS (text messaging). The SMS protocol is supported only in
    the following Amazon Web Services Regions. US East (N. Virginia) (us-east-1) US West (Oregon) (us-west-2) Europe
    (Ireland) (eu-west-1) Asia Pacific (Tokyo) (ap-northeast-1) Asia Pacific (Singapore) (ap-southeast-1) Asia Pacific
    (Sydney) (ap-southeast-2) For a list of countries/regions where SMS text messages can be sent, and the latest Amazon
    Web Services Regions where SMS text messaging is supported, see Supported Regions and Countries in the Amazon SNS
    Developer Guide. For more in"""

    contact_endpoint: str = Field(alias="contactEndpoint")
    """The destination of the contact method, such as an email address or a mobile phone number. Use the E.164 format
    when specifying a mobile phone number. E.164 is a standard for the phone number structure used for international
    telecommunication. Phone numbers that follow this format can have a maximum of 15 digits, and they are prefixed with
    the plus character (+) and the country code. For example, a U.S. phone number in E.164 format would be specified as
    +1XXX5550100. For more information, see E.164 on Wikipedia."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the contact method during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateContactMethodRequestDict(TypedDict):
    protocol: ProtocolCreateContactMethodRequestOrStr
    contact_endpoint: str
    tags: NotRequired[list[TagModelDict]]
