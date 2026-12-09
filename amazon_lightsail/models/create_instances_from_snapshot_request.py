from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_on_request import AddOnRequest, AddOnRequestDict
from .enums.ip_address_type_amazon_lightsail_instances_api import IpAddressTypeAmazonLightsailInstancesApiOrStr
from .tag_model import TagModel, TagModelDict


class CreateInstancesFromSnapshotRequest(SdkBaseModel):
    instance_names: list[str] = Field(alias="instanceNames")
    """The names for your new instances."""

    attached_disk_mapping: Optional[dict[str, Any]] = Field(default=UNSET, alias="attachedDiskMapping")
    """An object containing information about one or more disk mappings."""

    availability_zone: str = Field(alias="availabilityZone")
    """The Availability Zone where you want to create your instances. Use the following formatting: us-east-2a (case
    sensitive). You can get a list of Availability Zones by using the get regions operation. Be sure to add the include
    Availability Zones parameter to your request."""

    instance_snapshot_name: Optional[str] = Field(default=UNSET, alias="instanceSnapshotName")
    """The name of the instance snapshot on which you are basing your new instances. Use the get instance snapshots
    operation to return information about your existing snapshots. Constraint: This parameter cannot be defined together
    with the source instance name parameter. The instance snapshot name and source instance name parameters are mutually
    exclusive."""

    bundle_id: str = Field(alias="bundleId")
    """The bundle of specification information for your virtual private server (or instance), including the pricing plan
    (micro_x_x)."""

    user_data: Optional[str] = Field(default=UNSET, alias="userData")
    """You can create a launch script that configures a server with additional user data. For example, apt-get -y
    update. Depending on the machine image you choose, the command to get software on your instance varies. Amazon Linux
    and CentOS use yum, Debian and Ubuntu use apt-get, and FreeBSD uses pkg. For a complete list, see the Amazon
    Lightsail Developer Guide."""

    key_pair_name: Optional[str] = Field(default=UNSET, alias="keyPairName")
    """The name for your key pair."""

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

    source_instance_name: Optional[str] = Field(default=UNSET, alias="sourceInstanceName")
    """The name of the source instance from which the source automatic snapshot was created. Constraints: This parameter
    cannot be defined together with the instance snapshot name parameter. The source instance name and instance snapshot
    name parameters are mutually exclusive. Define this parameter only when creating a new instance from an automatic
    snapshot. For more information, see the Amazon Lightsail Developer Guide."""

    restore_date: Optional[str] = Field(default=UNSET, alias="restoreDate")
    """The date of the automatic snapshot to use for the new instance. Use the get auto snapshots operation to identify
    the dates of the available automatic snapshots. Constraints: Must be specified in YYYY-MM-DD format. This parameter
    cannot be defined together with the use latest restorable auto snapshot parameter. The restore date and use latest
    restorable auto snapshot parameters are mutually exclusive. Define this parameter only when creating a new instance
    from an automatic snapshot. For more information, see the Amazon Lightsail Developer Guide."""

    use_latest_restorable_auto_snapshot: Optional[bool] = Field(default=UNSET, alias="useLatestRestorableAutoSnapshot")
    """A Boolean value to indicate whether to use the latest available automatic snapshot. Constraints: This parameter
    cannot be defined together with the restore date parameter. The use latest restorable auto snapshot and restore date
    parameters are mutually exclusive. Define this parameter only when creating a new instance from an automatic
    snapshot. For more information, see the Amazon Lightsail Developer Guide."""


class CreateInstancesFromSnapshotRequestDict(TypedDict):
    instance_names: list[str]
    attached_disk_mapping: NotRequired[dict[str, Any]]
    availability_zone: str
    instance_snapshot_name: NotRequired[str]
    bundle_id: str
    user_data: NotRequired[str]
    key_pair_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    add_ons: NotRequired[list[AddOnRequestDict]]
    ip_address_type: NotRequired[IpAddressTypeAmazonLightsailInstancesApiOrStr]
    source_instance_name: NotRequired[str]
    restore_date: NotRequired[str]
    use_latest_restorable_auto_snapshot: NotRequired[bool]
