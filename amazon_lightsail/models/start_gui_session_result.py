from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class StartGuiSessionResult(SdkBaseModel):
    operations: Optional[list[Operation]] = UNSET
    """The available API operations."""


class StartGuiSessionResultDict(TypedDict):
    operations: NotRequired[list[OperationDict]]
