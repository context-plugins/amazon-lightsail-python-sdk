from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attribute_name import AttributeNameOrStr


class UpdateLoadBalancerAttributeRequest(SdkBaseModel):
    load_balancer_name: str = Field(alias="loadBalancerName")
    """The name of the load balancer that you want to modify (my-load-balancer."""

    attribute_name: AttributeNameOrStr = Field(alias="attributeName")
    """The name of the attribute you want to update."""

    attribute_value: str = Field(alias="attributeValue")
    """The value that you want to specify for the attribute name. The following values are supported depending on what
    you specify for the attributeName request parameter: If you specify HealthCheckPath for the attributeName request
    parameter, then the attributeValue request parameter must be the path to ping on the target (for example,
    /weather/us/wa/seattle). If you specify SessionStickinessEnabled for the attributeName request parameter, then the
    attributeValue request parameter must be true to activate session stickiness or false to deactivate session
    stickiness. If you specify SessionStickiness_"""


class UpdateLoadBalancerAttributeRequestDict(TypedDict):
    load_balancer_name: str
    attribute_name: AttributeNameOrStr
    attribute_value: str
