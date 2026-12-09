from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeR53HostedZoneDeletionState(str, Enum):
    """The status code for the deletion state. Following are the possible values: SUCCEEDED - The hosted zone was
    successfully deleted. PENDING - The hosted zone deletion is in progress. FAILED - The hosted zone deletion failed.
    STARTED - The hosted zone deletion started."""

    SUCCEEDED = "SUCCEEDED"
    PENDING = "PENDING"
    FAILED = "FAILED"
    STARTED = "STARTED"

    __str__ = str.__str__


CodeR53HostedZoneDeletionStateOrStr: TypeAlias = Annotated[
    CodeR53HostedZoneDeletionState | str, open_enum_validator(CodeR53HostedZoneDeletionState)
]
