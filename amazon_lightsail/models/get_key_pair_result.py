from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair import KeyPair, KeyPairDict


class GetKeyPairResult(SdkBaseModel):
    key_pair: Optional[KeyPair] = Field(default=UNSET, alias="keyPair")


class GetKeyPairResultDict(TypedDict):
    key_pair: NotRequired[KeyPairDict]
