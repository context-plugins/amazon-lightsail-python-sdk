from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailAlarmsApi(str, Enum):
    LIGHTSAIL_20161128_DELETE_ALARM = "Lightsail_20161128.DeleteAlarm"

    __str__ = str.__str__


XAmzTargetAmazonLightsailAlarmsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailAlarmsApi | str, open_enum_validator(XAmzTargetAmazonLightsailAlarmsApi)
]
