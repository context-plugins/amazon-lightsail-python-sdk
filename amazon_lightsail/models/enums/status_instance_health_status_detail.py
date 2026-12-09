from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceHealthStatusDetail(str, Enum):
    """The status. The following values are possible: passed - The check passed. failed - The check failed. initializing
    - The check is in progress. insufficient-data - There isn't enough data yet to determine the result."""

    PASSED = "passed"
    FAILED = "failed"
    INSUFFICIENT_DATA = "insufficient-data"
    INITIALIZING = "initializing"

    __str__ = str.__str__


StatusInstanceHealthStatusDetailOrStr: TypeAlias = Annotated[
    StatusInstanceHealthStatusDetail | str, open_enum_validator(StatusInstanceHealthStatusDetail)
]
