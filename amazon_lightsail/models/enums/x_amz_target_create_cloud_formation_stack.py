from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCloudFormationStack(str, Enum):
    LIGHTSAIL_20161128_CREATE_CLOUD_FORMATION_STACK = "Lightsail_20161128.CreateCloudFormationStack"

    __str__ = str.__str__


XAmzTargetCreateCloudFormationStackOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCloudFormationStack | str, open_enum_validator(XAmzTargetCreateCloudFormationStack)
]
