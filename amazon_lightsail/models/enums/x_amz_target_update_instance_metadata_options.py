from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInstanceMetadataOptions(str, Enum):
    LIGHTSAIL_20161128_UPDATE_INSTANCE_METADATA_OPTIONS = "Lightsail_20161128.UpdateInstanceMetadataOptions"

    __str__ = str.__str__


XAmzTargetUpdateInstanceMetadataOptionsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInstanceMetadataOptions | str, open_enum_validator(XAmzTargetUpdateInstanceMetadataOptions)
]
