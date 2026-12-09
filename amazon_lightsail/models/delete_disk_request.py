from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDiskRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The unique name of the disk you want to delete (my-disk)."""

    force_delete_add_ons: Optional[bool] = Field(default=UNSET, alias="forceDeleteAddOns")
    """A Boolean value to indicate whether to delete all add-ons for the disk."""


class DeleteDiskRequestDict(TypedDict):
    disk_name: str
    force_delete_add_ons: NotRequired[bool]
