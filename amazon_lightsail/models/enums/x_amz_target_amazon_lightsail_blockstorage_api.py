from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailBlockstorageApi(str, Enum):
    LIGHTSAIL_20161128_ATTACH_DISK = "Lightsail_20161128.AttachDisk"

    __str__ = str.__str__


XAmzTargetAmazonLightsailBlockstorageApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailBlockstorageApi | str, open_enum_validator(XAmzTargetAmazonLightsailBlockstorageApi)
]
