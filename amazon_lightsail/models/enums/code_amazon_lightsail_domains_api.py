from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonLightsailDomainsApi(str, Enum):
    """The status code for the name servers update. Following are the possible values: SUCCEEDED - The name server
    records were successfully updated. PENDING - The name server record update is in progress. FAILED - The name server
    record update failed. STARTED - The automatic name server record update started."""

    SUCCEEDED = "SUCCEEDED"
    PENDING = "PENDING"
    FAILED = "FAILED"
    STARTED = "STARTED"

    __str__ = str.__str__


CodeAmazonLightsailDomainsApiOrStr: TypeAlias = Annotated[
    CodeAmazonLightsailDomainsApi | str, open_enum_validator(CodeAmazonLightsailDomainsApi)
]
