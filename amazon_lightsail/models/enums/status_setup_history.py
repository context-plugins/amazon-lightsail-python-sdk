from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSetupHistory(str, Enum):
    """The status of the request."""

    SUCCEEDED = "succeeded"
    FAILED = "failed"
    IN_PROGRESS = "inProgress"

    __str__ = str.__str__


StatusSetupHistoryOrStr: TypeAlias = Annotated[StatusSetupHistory | str, open_enum_validator(StatusSetupHistory)]
