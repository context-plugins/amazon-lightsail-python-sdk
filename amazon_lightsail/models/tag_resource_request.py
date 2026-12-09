from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the resource to which you are adding tags."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to which you want to add a tag."""

    tags: list[TagModel]
    """The tag key and optional value."""


class TagResourceRequestDict(TypedDict):
    resource_name: str
    resource_arn: NotRequired[str]
    tags: list[TagModelDict]
