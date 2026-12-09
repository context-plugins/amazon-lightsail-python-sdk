from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_get_contact_methods_request import ProtocolGetContactMethodsRequestOrStr


class GetContactMethodsRequest(SdkBaseModel):
    protocols: Optional[list[ProtocolGetContactMethodsRequestOrStr]] = UNSET
    """The protocols used to send notifications, such as Email, or SMS (text messaging). Specify a protocol in your
    request to return information about a specific contact method protocol."""


class GetContactMethodsRequestDict(TypedDict):
    protocols: NotRequired[list[ProtocolGetContactMethodsRequestOrStr]]
