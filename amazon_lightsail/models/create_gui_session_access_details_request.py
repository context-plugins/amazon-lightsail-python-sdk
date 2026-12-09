from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateGuiSessionAccessDetailsRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The resource name."""


class CreateGuiSessionAccessDetailsRequestDict(TypedDict):
    resource_name: str
