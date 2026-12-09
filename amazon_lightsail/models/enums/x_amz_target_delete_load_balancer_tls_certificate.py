from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLoadBalancerTlsCertificate(str, Enum):
    LIGHTSAIL_20161128_DELETE_LOAD_BALANCER_TLS_CERTIFICATE = "Lightsail_20161128.DeleteLoadBalancerTlsCertificate"

    __str__ = str.__str__


XAmzTargetDeleteLoadBalancerTlsCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLoadBalancerTlsCertificate | str, open_enum_validator(XAmzTargetDeleteLoadBalancerTlsCertificate)
]
