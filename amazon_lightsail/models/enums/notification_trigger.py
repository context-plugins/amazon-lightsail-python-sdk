from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationTrigger(str, Enum):
    OK = "OK"
    ALARM = "ALARM"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


NotificationTriggerOrStr: TypeAlias = Annotated[NotificationTrigger | str, open_enum_validator(NotificationTrigger)]
