from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Message(str, Enum):
    """A message that provides a reason for a Failed or Defaulted synchronization status. The following messages are
    possible: SYNC_ON_HOLD - The synchronization has not yet happened. This status message occurs immediately after you
    create your first Lightsail bucket. This status message should change after the first synchronization happens,
    approximately 1 hour after the first bucket is created. DEFAULTED_FOR_SLR_MISSING - The synchronization failed
    because the required service-linked role is missing from your Amazon Web Services account. The account-level BPA
    configuration for your Lightsail bucket"""

    DEFAULTED_FOR_SLR_MISSING = "DEFAULTED_FOR_SLR_MISSING"
    SYNC_ON_HOLD = "SYNC_ON_HOLD"
    DEFAULTED_FOR_SLR_MISSING_ON_HOLD = "DEFAULTED_FOR_SLR_MISSING_ON_HOLD"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


MessageOrStr: TypeAlias = Annotated[Message | str, open_enum_validator(Message)]
