from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_update_instance_metadata_options_request import (
    HttpEndpointUpdateInstanceMetadataOptionsRequestOrStr,
)
from .enums.http_protocol_ipv6_update_instance_metadata_options_request import (
    HttpProtocolIpv6UpdateInstanceMetadataOptionsRequestOrStr,
)
from .enums.http_tokens_update_instance_metadata_options_request import (
    HttpTokensUpdateInstanceMetadataOptionsRequestOrStr,
)


class UpdateInstanceMetadataOptionsRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the instance for which to update metadata parameters."""

    http_tokens: Optional[HttpTokensUpdateInstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="httpTokens"
    )
    """The state of token usage for your instance metadata requests. If the parameter is not specified in the request,
    the default state is optional. If the state is optional, you can choose whether to retrieve instance metadata with a
    signed token header on your request. If you retrieve the IAM role credentials without a token, the version 1.0 role
    credentials are returned. If you retrieve the IAM role credentials by using a valid signed token, the version 2.0
    role credentials are returned. If the state is required, you must send a signed token header with all instance
    metadata retrieval requests. I"""

    http_endpoint: Optional[HttpEndpointUpdateInstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="httpEndpoint"
    )
    """Enables or disables the HTTP metadata endpoint on your instances. If this parameter is not specified, the
    existing state is maintained. If you specify a value of disabled, you cannot access your instance metadata."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="httpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. A larger number means that the instance
    metadata requests can travel farther. If no parameter is specified, the existing state is maintained."""

    http_protocol_ipv6: Optional[HttpProtocolIpv6UpdateInstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="httpProtocolIpv6"
    )
    """Enables or disables the IPv6 endpoint for the instance metadata service. This setting applies only when the HTTP
    metadata endpoint is enabled. This parameter is available only for instances in the Europe (Stockholm) Amazon Web
    Services Region (eu-north-1)."""


class UpdateInstanceMetadataOptionsRequestDict(TypedDict):
    instance_name: str
    http_tokens: NotRequired[HttpTokensUpdateInstanceMetadataOptionsRequestOrStr]
    http_endpoint: NotRequired[HttpEndpointUpdateInstanceMetadataOptionsRequestOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6UpdateInstanceMetadataOptionsRequestOrStr]
