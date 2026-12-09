from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpoint(str, Enum):
    """Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled. If the value is disabled,
    you cannot access your instance metadata."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointOrStr: TypeAlias = Annotated[HttpEndpoint | str, open_enum_validator(HttpEndpoint)]
