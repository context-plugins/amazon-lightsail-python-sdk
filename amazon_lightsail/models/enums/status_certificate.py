from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCertificate(str, Enum):
    """The validation status of the certificate."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    ISSUED = "ISSUED"
    INACTIVE = "INACTIVE"
    EXPIRED = "EXPIRED"
    VALIDATION_TIMED_OUT = "VALIDATION_TIMED_OUT"
    REVOKED = "REVOKED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusCertificateOrStr: TypeAlias = Annotated[StatusCertificate | str, open_enum_validator(StatusCertificate)]
