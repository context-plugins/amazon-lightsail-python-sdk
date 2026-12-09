from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportKeyPairRequest(SdkBaseModel):
    key_pair_name: str = Field(alias="keyPairName")
    """The name of the key pair for which you want to import the public key."""

    public_key_base64: str = Field(alias="publicKeyBase64")
    """A base64-encoded public key of the ssh-rsa type."""


class ImportKeyPairRequestDict(TypedDict):
    key_pair_name: str
    public_key_base64: str
