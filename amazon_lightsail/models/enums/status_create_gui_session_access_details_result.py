from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateGuiSessionAccessDetailsResult(str, Enum):
    """The status of the operation."""

    START_EXPIRED = "startExpired"
    NOT_STARTED = "notStarted"
    STARTED = "started"
    STARTING = "starting"
    STOPPED = "stopped"
    STOPPING = "stopping"
    SETTING_UP_INSTANCE = "settingUpInstance"
    FAILED_INSTANCE_CREATION = "failedInstanceCreation"
    FAILED_STARTING_GUI_SESSION = "failedStartingGUISession"
    FAILED_STOPPING_GUI_SESSION = "failedStoppingGUISession"

    __str__ = str.__str__


StatusCreateGuiSessionAccessDetailsResultOrStr: TypeAlias = Annotated[
    StatusCreateGuiSessionAccessDetailsResult | str, open_enum_validator(StatusCreateGuiSessionAccessDetailsResult)
]
