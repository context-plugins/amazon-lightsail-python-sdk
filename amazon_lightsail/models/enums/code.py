from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """The status code for the automated DNS record creation. Following are the possible values: SUCCEEDED - The
    validation records were successfully added to the domain. STARTED - The automatic DNS record creation has started.
    FAILED - The validation records failed to be added to the domain."""

    SUCCEEDED = "SUCCEEDED"
    STARTED = "STARTED"
    FAILED = "FAILED"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
