from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationStatusLoadBalancerTlsCertificateDomainValidationRecord(str, Enum):
    """The validation status. Valid values are listed below."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


ValidationStatusLoadBalancerTlsCertificateDomainValidationRecordOrStr: TypeAlias = Annotated[
    ValidationStatusLoadBalancerTlsCertificateDomainValidationRecord | str,
    open_enum_validator(ValidationStatusLoadBalancerTlsCertificateDomainValidationRecord),
]
