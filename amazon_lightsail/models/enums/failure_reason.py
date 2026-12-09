from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureReason(str, Enum):
    """The validation failure reason, if any, of the certificate. The following failure reasons are possible:
    NO_AVAILABLE_CONTACTS - This failure applies to email validation, which is not available for Lightsail certificates.
    ADDITIONAL_VERIFICATION_REQUIRED - Lightsail requires additional information to process this certificate request.
    This can happen as a fraud-protection measure, such as when the domain ranks within the Alexa top 1000 websites. To
    provide the required information, use the AWS Support Center to contact AWS Support. You cannot request a
    certificate for Amazon-owned domain names su"""

    NO_AVAILABLE_CONTACTS = "NO_AVAILABLE_CONTACTS"
    ADDITIONAL_VERIFICATION_REQUIRED = "ADDITIONAL_VERIFICATION_REQUIRED"
    DOMAIN_NOT_ALLOWED = "DOMAIN_NOT_ALLOWED"
    INVALID_PUBLIC_DOMAIN = "INVALID_PUBLIC_DOMAIN"
    OTHER = "OTHER"

    __str__ = str.__str__


FailureReasonOrStr: TypeAlias = Annotated[FailureReason | str, open_enum_validator(FailureReason)]
