from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetContainerApiMetadataResult(SdkBaseModel):
    metadata: Optional[list[str]] = UNSET
    """Metadata about Lightsail containers, such as the current version of the Lightsail Control (lightsailctl)
    plugin."""


class GetContainerApiMetadataResultDict(TypedDict):
    metadata: NotRequired[list[str]]
