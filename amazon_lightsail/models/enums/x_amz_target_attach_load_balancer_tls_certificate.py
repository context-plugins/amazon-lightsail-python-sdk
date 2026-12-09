from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAttachLoadBalancerTlsCertificate(str, Enum):
    LIGHTSAIL_20161128_ATTACH_LOAD_BALANCER_TLS_CERTIFICATE = "Lightsail_20161128.AttachLoadBalancerTlsCertificate"

    __str__ = str.__str__


XAmzTargetAttachLoadBalancerTlsCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetAttachLoadBalancerTlsCertificate | str, open_enum_validator(XAmzTargetAttachLoadBalancerTlsCertificate)
]
