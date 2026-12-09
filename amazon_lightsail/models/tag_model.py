from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the tag. Constraints: Tag keys accept a maximum of 128 letters, numbers, spaces in UTF-8, or the
    following characters: + - = . _ : / @"""

    value: Optional[str] = UNSET
    """The value of the tag. Constraints: Tag values accept a maximum of 256 letters, numbers, spaces in UTF-8, or the
    following characters: + - = . _ : / @"""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
