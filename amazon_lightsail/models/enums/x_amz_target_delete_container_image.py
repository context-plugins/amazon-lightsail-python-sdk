from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContainerImage(str, Enum):
    LIGHTSAIL_20161128_DELETE_CONTAINER_IMAGE = "Lightsail_20161128.DeleteContainerImage"

    __str__ = str.__str__


XAmzTargetDeleteContainerImageOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContainerImage | str, open_enum_validator(XAmzTargetDeleteContainerImage)
]
