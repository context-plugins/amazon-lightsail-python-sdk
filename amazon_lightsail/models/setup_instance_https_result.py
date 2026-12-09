from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class SetupInstanceHttpsResult(SdkBaseModel):
    operations: Optional[list[Operation]] = UNSET
    """The available API operations for SetupInstanceHttps."""


class SetupInstanceHttpsResultDict(TypedDict):
    operations: NotRequired[list[OperationDict]]
