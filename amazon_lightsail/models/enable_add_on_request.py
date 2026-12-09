from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .add_on_request import AddOnRequest, AddOnRequestDict


class EnableAddOnRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the source resource for which to enable or modify the add-on."""

    add_on_request: AddOnRequest = Field(alias="addOnRequest")


class EnableAddOnRequestDict(TypedDict):
    resource_name: str
    add_on_request: AddOnRequestDict
