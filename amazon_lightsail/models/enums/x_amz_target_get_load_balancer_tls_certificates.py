from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoadBalancerTlsCertificates(str, Enum):
    LIGHTSAIL_20161128_GET_LOAD_BALANCER_TLS_CERTIFICATES = "Lightsail_20161128.GetLoadBalancerTlsCertificates"

    __str__ = str.__str__


XAmzTargetGetLoadBalancerTlsCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoadBalancerTlsCertificates | str, open_enum_validator(XAmzTargetGetLoadBalancerTlsCertificates)
]
