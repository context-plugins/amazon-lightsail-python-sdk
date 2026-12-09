from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.protocol_delete_contact_method_request import ProtocolDeleteContactMethodRequestOrStr


class DeleteContactMethodRequest(SdkBaseModel):
    protocol: ProtocolDeleteContactMethodRequestOrStr
    """The protocol that will be deleted, such as Email or SMS (text messaging). To delete an Email and an SMS contact
    method if you added both, you must run separate DeleteContactMethod actions to delete each protocol."""


class DeleteContactMethodRequestDict(TypedDict):
    protocol: ProtocolDeleteContactMethodRequestOrStr
