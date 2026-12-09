from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RenewalStatus(str, Enum):
    """The renewal status of the certificate. The following renewal status are possible: PendingAutoRenewal - Lightsail
    is attempting to automatically validate the domain names of the certificate. No further action is required.
    PendingValidation - Lightsail couldn't automatically validate one or more domain names of the certificate. You must
    take action to validate these domain names or the certificate won't be renewed. Check to make sure your
    certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.
    Success - All domain names in the certificate are"""

    PENDING_AUTO_RENEWAL = "PendingAutoRenewal"
    PENDING_VALIDATION = "PendingValidation"
    SUCCESS = "Success"
    FAILED = "Failed"

    __str__ = str.__str__


RenewalStatusOrStr: TypeAlias = Annotated[RenewalStatus | str, open_enum_validator(RenewalStatus)]
