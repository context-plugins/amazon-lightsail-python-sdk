from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopGuiSessionRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The resource name."""


class StopGuiSessionRequestDict(TypedDict):
    resource_name: str
