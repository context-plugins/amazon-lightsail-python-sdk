from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartGuiSessionRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The resource name."""


class StartGuiSessionRequestDict(TypedDict):
    resource_name: str
