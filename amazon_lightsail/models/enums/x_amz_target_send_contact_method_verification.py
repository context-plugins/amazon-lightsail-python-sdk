from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSendContactMethodVerification(str, Enum):
    LIGHTSAIL_20161128_SEND_CONTACT_METHOD_VERIFICATION = "Lightsail_20161128.SendContactMethodVerification"

    __str__ = str.__str__


XAmzTargetSendContactMethodVerificationOrStr: TypeAlias = Annotated[
    XAmzTargetSendContactMethodVerification | str, open_enum_validator(XAmzTargetSendContactMethodVerification)
]
