from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsVpcPeeredResult(SdkBaseModel):
    is_peered: Optional[bool] = Field(default=UNSET, alias="isPeered")
    """Returns true if the Lightsail VPC is peered; otherwise, false."""


class IsVpcPeeredResultDict(TypedDict):
    is_peered: NotRequired[bool]
