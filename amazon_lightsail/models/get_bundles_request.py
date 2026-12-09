from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.app_category_amazon_lightsail_bundles_api import AppCategoryAmazonLightsailBundlesApiOrStr


class GetBundlesRequest(SdkBaseModel):
    include_inactive: Optional[bool] = Field(default=UNSET, alias="includeInactive")
    """A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your
    request."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetBundles request. If your results are paginated, the response will return a next page token that you can specify
    as the page token in a subsequent request."""

    app_category: Optional[AppCategoryAmazonLightsailBundlesApiOrStr] = Field(default=UNSET, alias="appCategory")
    """Returns a list of bundles that are specific to Lightsail for Research. You must use this parameter to view
    Lightsail for Research bundles."""


class GetBundlesRequestDict(TypedDict):
    include_inactive: NotRequired[bool]
    page_token: NotRequired[str]
    app_category: NotRequired[AppCategoryAmazonLightsailBundlesApiOrStr]
