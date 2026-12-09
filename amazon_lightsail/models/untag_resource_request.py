from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the resource from which you are removing a tag."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource from which you want to remove a tag."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The tag keys to delete from the specified resource."""


class UntagResourceRequestDict(TypedDict):
    resource_name: str
    resource_arn: NotRequired[str]
    tag_keys: list[str]
