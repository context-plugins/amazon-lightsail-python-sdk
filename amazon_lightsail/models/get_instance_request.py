from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInstanceRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance."""

    include_health_status: Optional[bool] = Field(default=UNSET, alias="includeHealthStatus")
    """Specifies whether to include the instance health status checks in the response of your request. When set to true,
    the response includes the instanceStatus and systemStatus of the instance. When omitted or set to false, the
    response doesn't include them."""


class GetInstanceRequestDict(TypedDict):
    instance_name: str
    include_health_status: NotRequired[bool]
