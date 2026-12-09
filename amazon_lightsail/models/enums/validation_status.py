from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationStatus(str, Enum):
    """The validation status of the record."""

    PENDING_VALIDATION = "PENDING_VALIDATION"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


ValidationStatusOrStr: TypeAlias = Annotated[ValidationStatus | str, open_enum_validator(ValidationStatus)]
