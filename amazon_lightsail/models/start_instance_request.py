from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_attribute_updates import InstanceAttributeUpdates, InstanceAttributeUpdatesDict


class StartInstanceRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance (a virtual private server) to start."""

    attribute_updates: Optional[InstanceAttributeUpdates] = Field(default=UNSET, alias="attributeUpdates")


class StartInstanceRequestDict(TypedDict):
    instance_name: str
    attribute_updates: NotRequired[InstanceAttributeUpdatesDict]
