from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_on_request import AddOnRequest, AddOnRequestDict
from .enums.ip_address_type_amazon_lightsail_instances_api import IpAddressTypeAmazonLightsailInstancesApiOrStr
from .tag_model import TagModel, TagModelDict


class CreateInstancesRequest(SdkBaseModel):
    instance_names: list[str] = Field(alias="instanceNames")
    """The names to use for your new Lightsail instances. Separate multiple values using quotation marks and commas, for
    example: ["MyFirstInstance","MySecondInstance"]"""

    availability_zone: str = Field(alias="availabilityZone")
    """The Availability Zone in which to create your instance. Use the following format: us-east-2a (case sensitive).
    You can get a list of Availability Zones by using the get regions operation. Be sure to add the include Availability
    Zones parameter to your request."""

    custom_image_name: Optional[str] = Field(default=UNSET, alias="customImageName")
    """(Discontinued) The name for your custom image. In releases prior to June 12, 2017, this parameter was ignored by
    the API. It is now discontinued."""

    blueprint_id: str = Field(alias="blueprintId")
    """The ID for a virtual private server image (app_wordpress_x_x or app_lamp_x_x). Use the get blueprints operation
    to return a list of available images (or blueprints). Use active blueprints when creating new instances. Inactive
    blueprints are listed to support customers with existing instances and are not necessarily available to create new
    instances. Blueprints are marked inactive when they become outdated due to operating system updates or new
    application releases."""

    bundle_id: str = Field(alias="bundleId")
    """The bundle of specification information for your virtual private server (or instance), including the pricing plan
    (medium_x_x)."""

    user_data: Optional[str] = Field(default=UNSET, alias="userData")
    """A launch script you can create that configures a server with additional user data. For example, you might want to
    run apt-get -y update. Depending on the machine image you choose, the command to get software on your instance
    varies. Amazon Linux and CentOS use yum, Debian and Ubuntu use apt-get, and FreeBSD uses pkg. For a complete list,
    see the Amazon Lightsail Developer Guide."""

    key_pair_name: Optional[str] = Field(default=UNSET, alias="keyPairName")
    """The name of your key pair."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""

    add_ons: Optional[list[AddOnRequest]] = Field(default=UNSET, alias="addOns")
    """An array of objects representing the add-ons to enable for the new instance."""

    ip_address_type: Optional[IpAddressTypeAmazonLightsailInstancesApiOrStr] = Field(
        default=UNSET, alias="ipAddressType"
    )
    """The IP address type for the instance. The possible values are ipv4 for IPv4 only, ipv6 for IPv6 only, and
    dualstack for IPv4 and IPv6. The default value is dualstack."""


class CreateInstancesRequestDict(TypedDict):
    instance_names: list[str]
    availability_zone: str
    custom_image_name: NotRequired[str]
    blueprint_id: str
    bundle_id: str
    user_data: NotRequired[str]
    key_pair_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    add_ons: NotRequired[list[AddOnRequestDict]]
    ip_address_type: NotRequired[IpAddressTypeAmazonLightsailInstancesApiOrStr]
