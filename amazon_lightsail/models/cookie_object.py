from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.option import OptionOrStr


class CookieObject(SdkBaseModel):
    option: Optional[OptionOrStr] = UNSET
    """Specifies which cookies to forward to the distribution's origin for a cache behavior: all, none, or allow-list to
    forward only the cookies specified in the cookiesAllowList parameter."""

    cookies_allow_list: Optional[list[str]] = Field(default=UNSET, alias="cookiesAllowList")
    """The specific cookies to forward to your distribution's origin."""


class CookieObjectDict(TypedDict):
    option: NotRequired[OptionOrStr]
    cookies_allow_list: NotRequired[list[str]]
