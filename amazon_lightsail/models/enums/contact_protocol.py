from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactProtocol(str, Enum):
    EMAIL = "Email"
    SMS = "SMS"

    __str__ = str.__str__


ContactProtocolOrStr: TypeAlias = Annotated[ContactProtocol | str, open_enum_validator(ContactProtocol)]
