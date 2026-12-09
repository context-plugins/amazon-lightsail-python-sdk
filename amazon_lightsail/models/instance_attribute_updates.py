from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceAttributeUpdates(SdkBaseModel):
    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The ID of the bundle to update the instance to. Specify one of the following values for the bundle ID: auto –
    Updates an instance that runs on a previous-generation bundle to the newer-generation equivalent of that bundle. For
    example, specify auto to update an instance that runs on small_2_0 to small_3_0. Newer-generation bundle ID –
    Updates an instance that runs on a previous-generation bundle to the specified bundle. For example, specify
    small_3_0 to update an instance that runs on small_2_0 to small_3_0. Original bundle ID – Updates an instance to the
    previous-generation bundle that it ran"""


class InstanceAttributeUpdatesDict(TypedDict):
    bundle_id: NotRequired[str]
