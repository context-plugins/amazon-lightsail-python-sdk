from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.add_on_type_disable_add_on_request import AddOnTypeDisableAddOnRequestOrStr


class DisableAddOnRequest(SdkBaseModel):
    add_on_type: AddOnTypeDisableAddOnRequestOrStr = Field(alias="addOnType")
    """The add-on type to disable."""

    resource_name: str = Field(alias="resourceName")
    """The name of the source resource for which to disable the add-on."""


class DisableAddOnRequestDict(TypedDict):
    add_on_type: AddOnTypeDisableAddOnRequestOrStr
    resource_name: str
