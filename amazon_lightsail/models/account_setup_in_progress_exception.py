from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountSetupInProgressException(SdkBaseModel):
    code: Optional[str] = UNSET
    docs: Optional[str] = UNSET
    message: Optional[str] = UNSET
    tip: Optional[str] = UNSET


class AccountSetupInProgressExceptionDict(TypedDict):
    code: NotRequired[str]
    docs: NotRequired[str]
    message: NotRequired[str]
    tip: NotRequired[str]
