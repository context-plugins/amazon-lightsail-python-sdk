from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteInstanceRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance to delete."""

    force_delete_add_ons: Optional[bool] = Field(default=UNSET, alias="forceDeleteAddOns")
    """A Boolean value to indicate whether to delete all add-ons for the instance."""


class DeleteInstanceRequestDict(TypedDict):
    instance_name: str
    force_delete_add_ons: NotRequired[bool]
