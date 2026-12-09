from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_access_details import InstanceAccessDetails, InstanceAccessDetailsDict


class GetInstanceAccessDetailsResult(SdkBaseModel):
    access_details: Optional[InstanceAccessDetails] = Field(default=UNSET, alias="accessDetails")


class GetInstanceAccessDetailsResultDict(TypedDict):
    access_details: NotRequired[InstanceAccessDetailsDict]
