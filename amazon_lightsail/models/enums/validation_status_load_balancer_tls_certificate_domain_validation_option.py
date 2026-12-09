from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationStatusLoadBalancerTlsCertificateDomainValidationOption(str, Enum):
    """The status of the domain validation. Valid values are listed below."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


ValidationStatusLoadBalancerTlsCertificateDomainValidationOptionOrStr: TypeAlias = Annotated[
    ValidationStatusLoadBalancerTlsCertificateDomainValidationOption | str,
    open_enum_validator(ValidationStatusLoadBalancerTlsCertificateDomainValidationOption),
]
