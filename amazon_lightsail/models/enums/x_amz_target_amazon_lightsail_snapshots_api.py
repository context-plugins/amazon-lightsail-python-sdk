from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailSnapshotsApi(str, Enum):
    LIGHTSAIL_20161128_EXPORT_SNAPSHOT = "Lightsail_20161128.ExportSnapshot"

    __str__ = str.__str__


XAmzTargetAmazonLightsailSnapshotsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailSnapshotsApi | str, open_enum_validator(XAmzTargetAmazonLightsailSnapshotsApi)
]
