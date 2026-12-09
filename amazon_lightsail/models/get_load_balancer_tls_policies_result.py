from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_tls_policy import LoadBalancerTlsPolicy, LoadBalancerTlsPolicyDict


class GetLoadBalancerTlsPoliciesResult(SdkBaseModel):
    tls_policies: Optional[list[LoadBalancerTlsPolicy]] = Field(default=UNSET, alias="tlsPolicies")
    """An array of objects that describe the TLS security policies that are available."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetLoadBalancerTlsPolicies request
    and specify the next page token using the pageToken parameter."""


class GetLoadBalancerTlsPoliciesResultDict(TypedDict):
    tls_policies: NotRequired[list[LoadBalancerTlsPolicyDict]]
    next_page_token: NotRequired[str]
