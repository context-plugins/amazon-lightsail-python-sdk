from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state import InstanceState, InstanceStateDict


class GetInstanceStateResult(SdkBaseModel):
    state: Optional[InstanceState] = UNSET


class GetInstanceStateResultDict(TypedDict):
    state: NotRequired[InstanceStateDict]
