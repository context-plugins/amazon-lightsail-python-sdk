from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonLightsailContactMethodsApi(str, Enum):
    """The current status of the contact method. A contact method has the following possible status: PendingVerification
    - The contact method has not yet been verified, and the verification has not yet expired. Valid - The contact method
    has been verified. InValid - An attempt was made to verify the contact method, but the verification has expired."""

    PENDING_VERIFICATION = "PendingVerification"
    VALID = "Valid"
    INVALID = "Invalid"

    __str__ = str.__str__


StatusAmazonLightsailContactMethodsApiOrStr: TypeAlias = Annotated[
    StatusAmazonLightsailContactMethodsApi | str, open_enum_validator(StatusAmazonLightsailContactMethodsApi)
]
