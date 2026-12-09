from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonLightsailSetupApi(str, Enum):
    """The status of the SetupInstanceHttps request."""

    SUCCEEDED = "succeeded"
    FAILED = "failed"
    IN_PROGRESS = "inProgress"

    __str__ = str.__str__


StatusAmazonLightsailSetupApiOrStr: TypeAlias = Annotated[
    StatusAmazonLightsailSetupApi | str, open_enum_validator(StatusAmazonLightsailSetupApi)
]
