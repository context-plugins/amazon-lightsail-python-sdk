from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryStringObject(SdkBaseModel):
    option: Optional[bool] = UNSET
    """Indicates whether the distribution forwards and caches based on query strings."""

    query_strings_allow_list: Optional[list[str]] = Field(default=UNSET, alias="queryStringsAllowList")
    """The specific query strings that the distribution forwards to the origin. Your distribution will cache content
    based on the specified query strings. If the option parameter is true, then your distribution forwards all query
    strings, regardless of what you specify using the queryStringsAllowList parameter."""


class QueryStringObjectDict(TypedDict):
    option: NotRequired[bool]
    query_strings_allow_list: NotRequired[list[str]]
