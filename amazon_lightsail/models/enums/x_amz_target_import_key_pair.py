from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportKeyPair(str, Enum):
    LIGHTSAIL_20161128_IMPORT_KEY_PAIR = "Lightsail_20161128.ImportKeyPair"

    __str__ = str.__str__


XAmzTargetImportKeyPairOrStr: TypeAlias = Annotated[
    XAmzTargetImportKeyPair | str, open_enum_validator(XAmzTargetImportKeyPair)
]
