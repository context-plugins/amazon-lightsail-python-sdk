from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolPolicy(str, Enum):
    """The protocol that your Amazon Lightsail distribution uses when establishing a connection with your origin to pull
    content."""

    HTTP_ONLY = "http-only"
    HTTPS_ONLY = "https-only"

    __str__ = str.__str__


ProtocolPolicyOrStr: TypeAlias = Annotated[ProtocolPolicy | str, open_enum_validator(ProtocolPolicy)]
