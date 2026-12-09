from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerImages(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_IMAGES = "Lightsail_20161128.GetContainerImages"

    __str__ = str.__str__


XAmzTargetGetContainerImagesOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerImages | str, open_enum_validator(XAmzTargetGetContainerImages)
]
