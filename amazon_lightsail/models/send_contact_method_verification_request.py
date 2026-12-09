from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SendContactMethodVerificationRequest(SdkBaseModel):
    protocol: Literal["Email"] = "Email"
    """The protocol to verify, such as Email or SMS (text messaging)."""


class SendContactMethodVerificationRequestDict(TypedDict):
    protocol: Literal["Email"]
