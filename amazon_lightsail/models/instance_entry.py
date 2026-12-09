from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.port_info_source import PortInfoSourceOrStr


class InstanceEntry(SdkBaseModel):
    source_name: str = Field(alias="sourceName")
    """The name of the export snapshot record, which contains the exported Lightsail instance snapshot that will be used
    as the source of the new Amazon EC2 instance. Use the get export snapshot records operation to get a list of export
    snapshot records that you can use to create a CloudFormation stack."""

    instance_type: str = Field(alias="instanceType")
    """The instance type (t2.micro) to use for the new Amazon EC2 instance."""

    port_info_source: PortInfoSourceOrStr = Field(alias="portInfoSource")
    """The port configuration to use for the new Amazon EC2 instance. The following configuration options are available:
    DEFAULT - Use the default firewall settings from the Lightsail instance blueprint. If this is specified, then IPv4
    and IPv6 will be configured for the new instance that is created in Amazon EC2. INSTANCE - Use the configured
    firewall settings from the source Lightsail instance. If this is specified, the new instance that is created in
    Amazon EC2 will be configured to match the configuration of the source Lightsail instance. For example, if the
    source instance is configured for dual"""

    user_data: Optional[str] = Field(default=UNSET, alias="userData")
    """A launch script you can create that configures a server with additional user data. For example, you might want to
    run apt-get -y update. Depending on the machine image you choose, the command to get software on your instance
    varies. Amazon Linux and CentOS use yum, Debian and Ubuntu use apt-get, and FreeBSD uses pkg."""

    availability_zone: str = Field(alias="availabilityZone")
    """The Availability Zone for the new Amazon EC2 instance."""


class InstanceEntryDict(TypedDict):
    source_name: str
    instance_type: str
    port_info_source: PortInfoSourceOrStr
    user_data: NotRequired[str]
    availability_zone: str
