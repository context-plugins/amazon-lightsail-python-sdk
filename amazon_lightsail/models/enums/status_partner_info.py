from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPartnerInfo(str, Enum):
    """The status of the partner membership. The following statuses are possible: Active – The membership is active, and
    the benefits of the current tier are available to the account. Suspended – The membership is suspended, and the
    benefits of the tier are not available to the account."""

    ACTIVE = "Active"
    SUSPENDED = "Suspended"

    __str__ = str.__str__


StatusPartnerInfoOrStr: TypeAlias = Annotated[StatusPartnerInfo | str, open_enum_validator(StatusPartnerInfo)]
