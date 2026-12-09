from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateKeyPairRequest(SdkBaseModel):
    key_pair_name: str = Field(alias="keyPairName")
    """The name for your new key pair."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateKeyPairRequestDict(TypedDict):
    key_pair_name: str
    tags: NotRequired[list[TagModelDict]]
