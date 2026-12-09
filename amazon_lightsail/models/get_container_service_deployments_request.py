from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetContainerServiceDeploymentsRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to return deployments."""


class GetContainerServiceDeploymentsRequestDict(TypedDict):
    service_name: str
