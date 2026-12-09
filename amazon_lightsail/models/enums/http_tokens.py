from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokens(str, Enum):
    """The state of token usage for your instance metadata requests. If the state is optional, you can choose whether to
    retrieve instance metadata with a signed token header on your request. If you retrieve the IAM role credentials
    without a token, the version 1.0 role credentials are returned. If you retrieve the IAM role credentials by using a
    valid signed token, the version 2.0 role credentials are returned. If the state is required, you must send a signed
    token header with all instance metadata retrieval requests. In this state, retrieving the IAM role credential always
    returns the version 2.0 c"""

    OPTIONAL = "optional"
    REQUIRED = "required"

    __str__ = str.__str__


HttpTokensOrStr: TypeAlias = Annotated[HttpTokens | str, open_enum_validator(HttpTokens)]
