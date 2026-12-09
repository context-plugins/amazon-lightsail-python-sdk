from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLoadBalancerTlsCertificate(str, Enum):
    """The validation status of the SSL/TLS certificate. Valid values are below."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    ISSUED = "ISSUED"
    INACTIVE = "INACTIVE"
    EXPIRED = "EXPIRED"
    VALIDATION_TIMED_OUT = "VALIDATION_TIMED_OUT"
    REVOKED = "REVOKED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StatusLoadBalancerTlsCertificateOrStr: TypeAlias = Annotated[
    StatusLoadBalancerTlsCertificate | str, open_enum_validator(StatusLoadBalancerTlsCertificate)
]
