from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetupInstanceHttps(str, Enum):
    LIGHTSAIL_20161128_SETUP_INSTANCE_HTTPS = "Lightsail_20161128.SetupInstanceHttps"

    __str__ = str.__str__


XAmzTargetSetupInstanceHttpsOrStr: TypeAlias = Annotated[
    XAmzTargetSetupInstanceHttps | str, open_enum_validator(XAmzTargetSetupInstanceHttps)
]
