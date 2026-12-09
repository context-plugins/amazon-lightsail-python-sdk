from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class CreateDomainEntryResult(SdkBaseModel):
    operation: Optional[Operation] = UNSET


class CreateDomainEntryResultDict(TypedDict):
    operation: NotRequired[OperationDict]
