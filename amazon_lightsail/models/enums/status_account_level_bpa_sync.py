from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAccountLevelBpaSync(str, Enum):
    """The status of the account-level BPA synchronization. The following statuses are possible: InSync - Account-level
    BPA is synchronized. The Amazon S3 account-level BPA configuration applies to your Lightsail buckets. NeverSynced -
    Synchronization has not yet happened. The Amazon S3 account-level BPA configuration does not apply to your Lightsail
    buckets. Failed - Synchronization failed. The Amazon S3 account-level BPA configuration does not apply to your
    Lightsail buckets. Defaulted - Synchronization failed and account-level BPA for your Lightsail buckets is defaulted
    to active. You might need t"""

    IN_SYNC = "InSync"
    FAILED = "Failed"
    NEVER_SYNCED = "NeverSynced"
    DEFAULTED = "Defaulted"

    __str__ = str.__str__


StatusAccountLevelBpaSyncOrStr: TypeAlias = Annotated[
    StatusAccountLevelBpaSync | str, open_enum_validator(StatusAccountLevelBpaSync)
]
