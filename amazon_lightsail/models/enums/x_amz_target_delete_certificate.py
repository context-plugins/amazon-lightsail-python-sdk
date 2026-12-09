from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCertificate(str, Enum):
    LIGHTSAIL_20161128_DELETE_CERTIFICATE = "Lightsail_20161128.DeleteCertificate"

    __str__ = str.__str__


XAmzTargetDeleteCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCertificate | str, open_enum_validator(XAmzTargetDeleteCertificate)
]
