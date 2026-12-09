from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerServiceHealthCheckConfig(SdkBaseModel):
    healthy_threshold: Optional[int] = Field(default=UNSET, alias="healthyThreshold")
    """The number of consecutive health checks successes required before moving the container to the Healthy state. The
    default value is 2."""

    unhealthy_threshold: Optional[int] = Field(default=UNSET, alias="unhealthyThreshold")
    """The number of consecutive health check failures required before moving the container to the Unhealthy state. The
    default value is 2."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The amount of time, in seconds, during which no response means a failed health check. You can specify between 2
    and 60 seconds. The default value is 2."""

    interval_seconds: Optional[int] = Field(default=UNSET, alias="intervalSeconds")
    """The approximate interval, in seconds, between health checks of an individual container. You can specify between 5
    and 300 seconds. The default value is 5."""

    path: Optional[str] = UNSET
    """The path on the container on which to perform the health check. The default value is /."""

    success_codes: Optional[str] = Field(default=UNSET, alias="successCodes")
    """The HTTP codes to use when checking for a successful response from a container. You can specify values between
    200 and 499. You can specify multiple values (for example, 200,202) or a range of values (for example, 200-299)."""


class ContainerServiceHealthCheckConfigDict(TypedDict):
    healthy_threshold: NotRequired[int]
    unhealthy_threshold: NotRequired[int]
    timeout_seconds: NotRequired[int]
    interval_seconds: NotRequired[int]
    path: NotRequired[str]
    success_codes: NotRequired[str]
