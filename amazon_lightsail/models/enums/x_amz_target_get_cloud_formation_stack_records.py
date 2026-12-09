from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCloudFormationStackRecords(str, Enum):
    LIGHTSAIL_20161128_GET_CLOUD_FORMATION_STACK_RECORDS = "Lightsail_20161128.GetCloudFormationStackRecords"

    __str__ = str.__str__


XAmzTargetGetCloudFormationStackRecordsOrStr: TypeAlias = Annotated[
    XAmzTargetGetCloudFormationStackRecords | str, open_enum_validator(XAmzTargetGetCloudFormationStackRecords)
]
