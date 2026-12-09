from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .add_on import AddOn, AddOnDict
from .enums.auto_mount_status import AutoMountStatusOrStr
from .enums.resource_type_disk import ResourceTypeDiskOrStr
from .enums.state_amazon_lightsail_blockstorage_api import StateAmazonLightsailBlockstorageApiOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class Disk(SdkBaseModel):
    name: Optional[str] = UNSET
    """The unique name of the disk."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the disk."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the disk was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeDiskOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (Disk)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    add_ons: Optional[list[AddOn]] = Field(default=UNSET, alias="addOns")
    """An array of objects representing the add-ons enabled on the disk."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB."""

    is_system_disk: Optional[bool] = Field(default=UNSET, alias="isSystemDisk")
    """A Boolean value indicating whether this disk is a system disk (has an operating system loaded on it)."""

    iops: Optional[int] = UNSET
    """The input/output operations per second (IOPS) of the disk."""

    path: Optional[str] = UNSET
    """The disk path."""

    state: Optional[StateAmazonLightsailBlockstorageApiOrStr] = UNSET
    """Describes the status of the disk."""

    attached_to: Optional[str] = Field(default=UNSET, alias="attachedTo")
    """The resources to which the disk is attached."""

    is_attached: Optional[bool] = Field(default=UNSET, alias="isAttached")
    """A Boolean value indicating whether the disk is attached."""

    attachment_state: Optional[str] = Field(default=UNSET, alias="attachmentState")
    """(Discontinued) The attachment state of the disk. In releases prior to November 14, 2017, this parameter returned
    attached for system disks in the API response. It is now discontinued, but still included in the response. Use
    isAttached instead."""

    gb_in_use: Optional[int] = Field(default=UNSET, alias="gbInUse")
    """(Discontinued) The number of GB in use by the disk. In releases prior to November 14, 2017, this parameter was
    not included in the API response. It is now discontinued."""

    auto_mount_status: Optional[AutoMountStatusOrStr] = Field(default=UNSET, alias="autoMountStatus")
    """The status of automatically mounting a storage disk to a virtual computer. This parameter only applies to
    Lightsail for Research resources."""


class DiskDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeDiskOrStr]
    tags: NotRequired[list[TagModelDict]]
    add_ons: NotRequired[list[AddOnDict]]
    size_in_gb: NotRequired[int]
    is_system_disk: NotRequired[bool]
    iops: NotRequired[int]
    path: NotRequired[str]
    state: NotRequired[StateAmazonLightsailBlockstorageApiOrStr]
    attached_to: NotRequired[str]
    is_attached: NotRequired[bool]
    attachment_state: NotRequired[str]
    gb_in_use: NotRequired[int]
    auto_mount_status: NotRequired[AutoMountStatusOrStr]
