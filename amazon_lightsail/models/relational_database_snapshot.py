from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_relational_database_snapshot import ResourceTypeRelationalDatabaseSnapshotOrStr
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class RelationalDatabaseSnapshot(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the database snapshot."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the database snapshot."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code for the database snapshot. Include this code in your email to support when you have questions
    about a database snapshot in Lightsail. This code enables our support team to look up your Lightsail information
    more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the database snapshot was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeRelationalDatabaseSnapshotOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    engine: Optional[str] = UNSET
    """The software of the database snapshot (for example, MySQL)"""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The database engine version for the database snapshot (for example, 5.7.23)."""

    size_in_gb: Optional[int] = Field(default=UNSET, alias="sizeInGb")
    """The size of the disk in GB (for example, 32) for the database snapshot."""

    state: Optional[str] = UNSET
    """The state of the database snapshot."""

    from_relational_database_name: Optional[str] = Field(default=UNSET, alias="fromRelationalDatabaseName")
    """The name of the source database from which the database snapshot was created."""

    from_relational_database_arn: Optional[str] = Field(default=UNSET, alias="fromRelationalDatabaseArn")
    """The Amazon Resource Name (ARN) of the database from which the database snapshot was created."""

    from_relational_database_bundle_id: Optional[str] = Field(default=UNSET, alias="fromRelationalDatabaseBundleId")
    """The bundle ID of the database from which the database snapshot was created."""

    from_relational_database_blueprint_id: Optional[str] = Field(
        default=UNSET, alias="fromRelationalDatabaseBlueprintId"
    )
    """The blueprint ID of the database from which the database snapshot was created. A blueprint describes the major
    engine version of a database."""


class RelationalDatabaseSnapshotDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeRelationalDatabaseSnapshotOrStr]
    tags: NotRequired[list[TagModelDict]]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    size_in_gb: NotRequired[int]
    state: NotRequired[str]
    from_relational_database_name: NotRequired[str]
    from_relational_database_arn: NotRequired[str]
    from_relational_database_bundle_id: NotRequired[str]
    from_relational_database_blueprint_id: NotRequired[str]
