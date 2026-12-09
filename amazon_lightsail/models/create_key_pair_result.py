from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair import KeyPair, KeyPairDict
from .operation import Operation, OperationDict


class CreateKeyPairResult(SdkBaseModel):
    key_pair: Optional[KeyPair] = Field(default=UNSET, alias="keyPair")
    public_key_base64: Optional[str] = Field(default=UNSET, alias="publicKeyBase64")
    """A base64-encoded public key of the ssh-rsa type."""

    private_key_base64: Optional[str] = Field(default=UNSET, alias="privateKeyBase64")
    """A base64-encoded RSA private key."""

    operation: Optional[Operation] = UNSET


class CreateKeyPairResultDict(TypedDict):
    key_pair: NotRequired[KeyPairDict]
    public_key_base64: NotRequired[str]
    private_key_base64: NotRequired[str]
    operation: NotRequired[OperationDict]
