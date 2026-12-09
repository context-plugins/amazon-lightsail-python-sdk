from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContainerApiMetadata(str, Enum):
    LIGHTSAIL_20161128_GET_CONTAINER_API_METADATA = "Lightsail_20161128.GetContainerAPIMetadata"

    __str__ = str.__str__


XAmzTargetGetContainerApiMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetGetContainerApiMetadata | str, open_enum_validator(XAmzTargetGetContainerApiMetadata)
]
