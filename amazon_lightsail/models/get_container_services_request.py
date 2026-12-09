from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetContainerServicesRequest(SdkBaseModel):
    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the container service for which to return information. When omitted, the response includes all of
    your container services in the Amazon Web Services Region where the request is made."""


class GetContainerServicesRequestDict(TypedDict):
    service_name: NotRequired[str]
