from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceMetadataOptions(str, Enum):
    """The state of the metadata option changes. The following states are possible: pending - The metadata options are
    being updated. The instance is not yet ready to process metadata traffic with the new selection. applied - The
    metadata options have been successfully applied to the instance."""

    PENDING = "pending"
    APPLIED = "applied"

    __str__ = str.__str__


StateInstanceMetadataOptionsOrStr: TypeAlias = Annotated[
    StateInstanceMetadataOptions | str, open_enum_validator(StateInstanceMetadataOptions)
]
