from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonLightsailBucketsApi(str, Enum):
    """The status of the access key. A status of Active means that the key is valid, while Inactive means it is not."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusAmazonLightsailBucketsApiOrStr: TypeAlias = Annotated[
    StatusAmazonLightsailBucketsApi | str, open_enum_validator(StatusAmazonLightsailBucketsApi)
]
