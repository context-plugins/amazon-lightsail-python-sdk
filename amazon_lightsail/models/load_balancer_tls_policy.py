from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoadBalancerTlsPolicy(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the TLS security policy."""

    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    """A Boolean value that indicates whether the TLS security policy is the default."""

    description: Optional[str] = UNSET
    """The description of the TLS security policy."""

    protocols: Optional[list[str]] = UNSET
    """The protocols used in a given TLS security policy."""

    ciphers: Optional[list[str]] = UNSET
    """The ciphers used by the TLS security policy. The ciphers are listed in order of preference."""


class LoadBalancerTlsPolicyDict(TypedDict):
    name: NotRequired[str]
    is_default: NotRequired[bool]
    description: NotRequired[str]
    protocols: NotRequired[list[str]]
    ciphers: NotRequired[list[str]]
