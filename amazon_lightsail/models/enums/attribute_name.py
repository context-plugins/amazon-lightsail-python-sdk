from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeName(str, Enum):
    """The name of the attribute you want to update."""

    HEALTH_CHECK_PATH = "HealthCheckPath"
    SESSION_STICKINESS_ENABLED = "SessionStickinessEnabled"
    SESSION_STICKINESS_LB_COOKIE_DURATION_SECONDS = "SessionStickiness_LB_CookieDurationSeconds"
    HTTPS_REDIRECTION_ENABLED = "HttpsRedirectionEnabled"
    TLS_POLICY_NAME = "TlsPolicyName"

    __str__ = str.__str__


AttributeNameOrStr: TypeAlias = Annotated[AttributeName | str, open_enum_validator(AttributeName)]
