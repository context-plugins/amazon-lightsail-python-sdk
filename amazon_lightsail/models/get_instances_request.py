from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInstancesRequest(SdkBaseModel):
    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetInstances request. If your results are paginated, the response will return a next page token that you can specify
    as the page token in a subsequent request."""

    include_health_status: Optional[bool] = Field(default=UNSET, alias="includeHealthStatus")
    """Specifies whether to include the instance health status checks of each instance in the response of your request.
    When set to true, the response includes the instanceStatus and systemStatus of each instance. When omitted or set to
    false, the response doesn't include them."""


class GetInstancesRequestDict(TypedDict):
    page_token: NotRequired[str]
    include_health_status: NotRequired[bool]
