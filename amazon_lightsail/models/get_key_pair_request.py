from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetKeyPairRequest(SdkBaseModel):
    key_pair_name: str = Field(alias="keyPairName")
    """The name of the key pair for which you are requesting information."""


class GetKeyPairRequestDict(TypedDict):
    key_pair_name: str
