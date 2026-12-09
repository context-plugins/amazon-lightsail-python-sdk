from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCertificate(str, Enum):
    LIGHTSAIL_20161128_CREATE_CERTIFICATE = "Lightsail_20161128.CreateCertificate"

    __str__ = str.__str__


XAmzTargetCreateCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCertificate | str, open_enum_validator(XAmzTargetCreateCertificate)
]
