from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_on_request import AddOnRequest, AddOnRequestDict
from .tag_model import TagModel, TagModelDict


class CreateDiskRequest(SdkBaseModel):
    disk_name: str = Field(alias="diskName")
    """The unique Lightsail disk name (my-disk)."""

    availability_zone: str = Field(alias="availabilityZone")
    """The Availability Zone where you want to create the disk (us-east-2a). Use the same Availability Zone as the
    Lightsail instance to which you want to attach the disk. Use the get regions operation to list the Availability
    Zones where Lightsail is currently available."""

    size_in_gb: int = Field(alias="sizeInGb")
    """The size of the disk in GB (32)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""

    add_ons: Optional[list[AddOnRequest]] = Field(default=UNSET, alias="addOns")
    """An array of objects that represent the add-ons to enable for the new disk."""


class CreateDiskRequestDict(TypedDict):
    disk_name: str
    availability_zone: str
    size_in_gb: int
    tags: NotRequired[list[TagModelDict]]
    add_ons: NotRequired[list[AddOnRequestDict]]
