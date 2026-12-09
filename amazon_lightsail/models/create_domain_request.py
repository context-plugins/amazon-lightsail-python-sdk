from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateDomainRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The domain name to manage (example.com)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateDomainRequestDict(TypedDict):
    domain_name: str
    tags: NotRequired[list[TagModelDict]]
