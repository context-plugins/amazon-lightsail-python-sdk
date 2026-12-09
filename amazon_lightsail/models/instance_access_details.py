from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.protocol_instance_access_details import ProtocolInstanceAccessDetailsOrStr
from .host_key_attributes import HostKeyAttributes, HostKeyAttributesDict
from .password_data import PasswordData, PasswordDataDict


class InstanceAccessDetails(SdkBaseModel):
    cert_key: Optional[str] = Field(default=UNSET, alias="certKey")
    """For SSH access, the public key to use when accessing your instance For OpenSSH clients (command line SSH), you
    should save this value to tempkey-cert.pub."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """For SSH access, the date on which the temporary keys expire."""

    ip_address: Optional[str] = Field(default=UNSET, alias="ipAddress")
    """The public IP address of the Amazon Lightsail instance."""

    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipv6Addresses")
    """The IPv6 address of the Amazon Lightsail instance."""

    password: Optional[str] = UNSET
    """For RDP access, the password for your Amazon Lightsail instance. Password will be an empty string if the password
    for your new instance is not ready yet. When you create an instance, it can take up to 15 minutes for the instance
    to be ready. If you create an instance using any key pair other than the default (LightsailDefaultKeyPair), password
    will always be an empty string. If you change the Administrator password on the instance, Lightsail will continue to
    return the original password value. When accessing the instance using RDP, you need to manually enter the
    Administrator password after ch"""

    password_data: Optional[PasswordData] = Field(default=UNSET, alias="passwordData")
    private_key: Optional[str] = Field(default=UNSET, alias="privateKey")
    """For SSH access, the temporary private key. For OpenSSH clients (command line SSH), you should save this value to
    tempkey)."""

    protocol: Optional[ProtocolInstanceAccessDetailsOrStr] = UNSET
    """The protocol for these Amazon Lightsail instance access details."""

    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The name of this Amazon Lightsail instance."""

    username: Optional[str] = UNSET
    """The user name to use when logging in to the Amazon Lightsail instance."""

    host_keys: Optional[list[HostKeyAttributes]] = Field(default=UNSET, alias="hostKeys")
    """Describes the public SSH host keys or the RDP certificate."""


class InstanceAccessDetailsDict(TypedDict):
    cert_key: NotRequired[str]
    expires_at: NotRequired[RFC3339DateTime]
    ip_address: NotRequired[str]
    ipv6_addresses: NotRequired[list[str]]
    password: NotRequired[str]
    password_data: NotRequired[PasswordDataDict]
    private_key: NotRequired[str]
    protocol: NotRequired[ProtocolInstanceAccessDetailsOrStr]
    instance_name: NotRequired[str]
    username: NotRequired[str]
    host_keys: NotRequired[list[HostKeyAttributesDict]]
