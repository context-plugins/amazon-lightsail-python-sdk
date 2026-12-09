from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonLightsailSnapshotsApi(str, Enum):
    """The status of the automatic snapshot."""

    SUCCESS = "Success"
    FAILED = "Failed"
    IN_PROGRESS = "InProgress"
    NOT_FOUND = "NotFound"

    __str__ = str.__str__


StatusAmazonLightsailSnapshotsApiOrStr: TypeAlias = Annotated[
    StatusAmazonLightsailSnapshotsApi | str, open_enum_validator(StatusAmazonLightsailSnapshotsApi)
]
