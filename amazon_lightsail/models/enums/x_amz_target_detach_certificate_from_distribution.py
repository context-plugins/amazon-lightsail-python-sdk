from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachCertificateFromDistribution(str, Enum):
    LIGHTSAIL_20161128_DETACH_CERTIFICATE_FROM_DISTRIBUTION = "Lightsail_20161128.DetachCertificateFromDistribution"

    __str__ = str.__str__


XAmzTargetDetachCertificateFromDistributionOrStr: TypeAlias = Annotated[
    XAmzTargetDetachCertificateFromDistribution | str, open_enum_validator(XAmzTargetDetachCertificateFromDistribution)
]
