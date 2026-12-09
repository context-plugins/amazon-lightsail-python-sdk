from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class OpenInstancePublicPortsResult(SdkBaseModel):
    operation: Optional[Operation] = UNSET


class OpenInstancePublicPortsResultDict(TypedDict):
    operation: NotRequired[OperationDict]
