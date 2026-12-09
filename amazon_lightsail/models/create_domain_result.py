from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class CreateDomainResult(SdkBaseModel):
    operation: Optional[Operation] = UNSET


class CreateDomainResultDict(TypedDict):
    operation: NotRequired[OperationDict]
