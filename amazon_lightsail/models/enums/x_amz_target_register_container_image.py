from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterContainerImage(str, Enum):
    LIGHTSAIL_20161128_REGISTER_CONTAINER_IMAGE = "Lightsail_20161128.RegisterContainerImage"

    __str__ = str.__str__


XAmzTargetRegisterContainerImageOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterContainerImage | str, open_enum_validator(XAmzTargetRegisterContainerImage)
]
