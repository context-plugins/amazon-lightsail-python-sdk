from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetOperationRequest(SdkBaseModel):
    operation_id: str = Field(alias="operationId")
    """A GUID used to identify the operation."""


class GetOperationRequestDict(TypedDict):
    operation_id: str
