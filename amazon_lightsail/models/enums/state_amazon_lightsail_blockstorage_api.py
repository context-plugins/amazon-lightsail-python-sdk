from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonLightsailBlockstorageApi(str, Enum):
    """Describes the status of the disk."""

    PENDING = "pending"
    ERROR = "error"
    AVAILABLE = "available"
    IN_USE = "in-use"
    UNKNOWN = "unknown"

    __str__ = str.__str__


StateAmazonLightsailBlockstorageApiOrStr: TypeAlias = Annotated[
    StateAmazonLightsailBlockstorageApi | str, open_enum_validator(StateAmazonLightsailBlockstorageApi)
]
