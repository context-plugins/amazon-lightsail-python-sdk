from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLoadBalancerTlsCertificate(str, Enum):
    LIGHTSAIL_20161128_CREATE_LOAD_BALANCER_TLS_CERTIFICATE = "Lightsail_20161128.CreateLoadBalancerTlsCertificate"

    __str__ = str.__str__


XAmzTargetCreateLoadBalancerTlsCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetCreateLoadBalancerTlsCertificate | str, open_enum_validator(XAmzTargetCreateLoadBalancerTlsCertificate)
]
