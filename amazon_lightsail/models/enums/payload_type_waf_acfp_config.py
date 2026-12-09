from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PayloadTypeWafAcfpConfig(str, Enum):
    """The content type of the request body of account creation requests. The following content types are possible: JSON
    – The request body is in JSON format. FORM_ENCODED – The request body is form encoded."""

    JSON = "JSON"
    FORM_ENCODED = "FORM_ENCODED"

    __str__ = str.__str__


PayloadTypeWafAcfpConfigOrStr: TypeAlias = Annotated[
    PayloadTypeWafAcfpConfig | str, open_enum_validator(PayloadTypeWafAcfpConfig)
]
