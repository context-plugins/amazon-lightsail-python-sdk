from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DownloadDefaultKeyPairResult(SdkBaseModel):
    public_key_base64: Optional[str] = Field(default=UNSET, alias="publicKeyBase64")
    """A base64-encoded public key of the ssh-rsa type."""

    private_key_base64: Optional[str] = Field(default=UNSET, alias="privateKeyBase64")
    """A base64-encoded RSA private key."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the default key pair was created."""


class DownloadDefaultKeyPairResultDict(TypedDict):
    public_key_base64: NotRequired[str]
    private_key_base64: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
