from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class GetInstanceResult(SdkBaseModel):
    instance: Optional[Instance] = UNSET


class GetInstanceResultDict(TypedDict):
    instance: NotRequired[InstanceDict]
