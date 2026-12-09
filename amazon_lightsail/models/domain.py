from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .domain_entry import DomainEntry, DomainEntryDict
from .enums.resource_type_operation import ResourceTypeOperationOrStr
from .registered_domain_delegation_info import RegisteredDomainDelegationInfo, RegisteredDomainDelegationInfoDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class Domain(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the domain."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the domain recordset
    (arn:aws:lightsail:global:123456789101:Domain/824cede0-abc7-4f84-8dbc-12345EXAMPLE)."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about an instance or another
    resource in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the domain recordset was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeOperationOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    domain_entries: Optional[list[DomainEntry]] = Field(default=UNSET, alias="domainEntries")
    """An array of key-value pairs containing information about the domain entries."""

    registered_domain_delegation_info: Optional[RegisteredDomainDelegationInfo] = Field(
        default=UNSET, alias="registeredDomainDelegationInfo"
    )


class DomainDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeOperationOrStr]
    tags: NotRequired[list[TagModelDict]]
    domain_entries: NotRequired[list[DomainEntryDict]]
    registered_domain_delegation_info: NotRequired[RegisteredDomainDelegationInfoDict]
