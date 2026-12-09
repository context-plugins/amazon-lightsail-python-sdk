from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteKeyPairRequest(SdkBaseModel):
    key_pair_name: str = Field(alias="keyPairName")
    """The name of the key pair to delete."""

    expected_fingerprint: Optional[str] = Field(default=UNSET, alias="expectedFingerprint")
    """The RSA fingerprint of the Lightsail default key pair to delete. The expectedFingerprint parameter is required
    only when specifying to delete a Lightsail default key pair."""


class DeleteKeyPairRequestDict(TypedDict):
    key_pair_name: str
    expected_fingerprint: NotRequired[str]
