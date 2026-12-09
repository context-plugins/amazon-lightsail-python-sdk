from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.headers_allow_list import HeadersAllowListOrStr
from .enums.option_header_object import OptionHeaderObjectOrStr


class HeaderObject(SdkBaseModel):
    option: Optional[OptionHeaderObjectOrStr] = UNSET
    """The headers that you want your distribution to forward to your origin and base caching on. You can configure your
    distribution to do one of the following: all - Forward all headers to your origin. none - Forward only the default
    headers. allow-list - Forward only the headers you specify using the headersAllowList parameter."""

    headers_allow_list: Optional[list[HeadersAllowListOrStr]] = Field(default=UNSET, alias="headersAllowList")
    """The specific headers to forward to your distribution's origin."""


class HeaderObjectDict(TypedDict):
    option: NotRequired[OptionHeaderObjectOrStr]
    headers_allow_list: NotRequired[list[HeadersAllowListOrStr]]
