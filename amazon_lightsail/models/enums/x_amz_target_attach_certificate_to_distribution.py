from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAttachCertificateToDistribution(str, Enum):
    LIGHTSAIL_20161128_ATTACH_CERTIFICATE_TO_DISTRIBUTION = "Lightsail_20161128.AttachCertificateToDistribution"

    __str__ = str.__str__


XAmzTargetAttachCertificateToDistributionOrStr: TypeAlias = Annotated[
    XAmzTargetAttachCertificateToDistribution | str, open_enum_validator(XAmzTargetAttachCertificateToDistribution)
]
