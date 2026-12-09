from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolDeleteContactMethodRequest(str, Enum):
    """The protocol that will be deleted, such as Email or SMS (text messaging). To delete an Email and an SMS contact
    method if you added both, you must run separate DeleteContactMethod actions to delete each protocol."""

    EMAIL = "Email"
    SMS = "SMS"

    __str__ = str.__str__


ProtocolDeleteContactMethodRequestOrStr: TypeAlias = Annotated[
    ProtocolDeleteContactMethodRequest | str, open_enum_validator(ProtocolDeleteContactMethodRequest)
]
