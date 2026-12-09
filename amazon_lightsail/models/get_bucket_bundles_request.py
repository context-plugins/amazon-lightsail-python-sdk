from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBucketBundlesRequest(SdkBaseModel):
    include_inactive: Optional[bool] = Field(default=UNSET, alias="includeInactive")
    """A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your
    request."""


class GetBucketBundlesRequestDict(TypedDict):
    include_inactive: NotRequired[bool]
