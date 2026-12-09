from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class CloseInstancePublicPortsResult(SdkBaseModel):
    operation: Optional[Operation] = UNSET


class CloseInstancePublicPortsResultDict(TypedDict):
    operation: NotRequired[OperationDict]
