from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDownloadDefaultKeyPair(str, Enum):
    LIGHTSAIL_20161128_DOWNLOAD_DEFAULT_KEY_PAIR = "Lightsail_20161128.DownloadDefaultKeyPair"

    __str__ = str.__str__


XAmzTargetDownloadDefaultKeyPairOrStr: TypeAlias = Annotated[
    XAmzTargetDownloadDefaultKeyPair | str, open_enum_validator(XAmzTargetDownloadDefaultKeyPair)
]
