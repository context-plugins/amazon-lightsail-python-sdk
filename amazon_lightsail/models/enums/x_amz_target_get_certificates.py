from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCertificates(str, Enum):
    LIGHTSAIL_20161128_GET_CERTIFICATES = "Lightsail_20161128.GetCertificates"

    __str__ = str.__str__


XAmzTargetGetCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetGetCertificates | str, open_enum_validator(XAmzTargetGetCertificates)
]
