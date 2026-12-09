from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint import HttpEndpointOrStr
from .enums.http_protocol_ipv6 import HttpProtocolIpv6OrStr
from .enums.http_tokens import HttpTokensOrStr
from .enums.state_instance_metadata_options import StateInstanceMetadataOptionsOrStr


class InstanceMetadataOptions(SdkBaseModel):
    state: Optional[StateInstanceMetadataOptionsOrStr] = UNSET
    """The state of the metadata option changes. The following states are possible: pending - The metadata options are
    being updated. The instance is not yet ready to process metadata traffic with the new selection. applied - The
    metadata options have been successfully applied to the instance."""

    http_tokens: Optional[HttpTokensOrStr] = Field(default=UNSET, alias="httpTokens")
    """The state of token usage for your instance metadata requests. If the state is optional, you can choose whether to
    retrieve instance metadata with a signed token header on your request. If you retrieve the IAM role credentials
    without a token, the version 1.0 role credentials are returned. If you retrieve the IAM role credentials by using a
    valid signed token, the version 2.0 role credentials are returned. If the state is required, you must send a signed
    token header with all instance metadata retrieval requests. In this state, retrieving the IAM role credential always
    returns the version 2.0 c"""

    http_endpoint: Optional[HttpEndpointOrStr] = Field(default=UNSET, alias="httpEndpoint")
    """Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled. If the value is disabled,
    you cannot access your instance metadata."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="httpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. A larger number means that the instance
    metadata requests can travel farther."""

    http_protocol_ipv6: Optional[HttpProtocolIpv6OrStr] = Field(default=UNSET, alias="httpProtocolIpv6")
    """Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled."""


class InstanceMetadataOptionsDict(TypedDict):
    state: NotRequired[StateInstanceMetadataOptionsOrStr]
    http_tokens: NotRequired[HttpTokensOrStr]
    http_endpoint: NotRequired[HttpEndpointOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6OrStr]
