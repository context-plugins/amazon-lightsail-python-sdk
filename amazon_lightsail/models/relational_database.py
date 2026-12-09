from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_relational_database import ResourceTypeRelationalDatabaseOrStr
from .pending_maintenance_action import PendingMaintenanceAction, PendingMaintenanceActionDict
from .pending_modified_relational_database_values import (
    PendingModifiedRelationalDatabaseValues,
    PendingModifiedRelationalDatabaseValuesDict,
)
from .relational_database_endpoint import RelationalDatabaseEndpoint, RelationalDatabaseEndpointDict
from .relational_database_hardware import RelationalDatabaseHardware, RelationalDatabaseHardwareDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class RelationalDatabase(SdkBaseModel):
    name: Optional[str] = UNSET
    """The unique name of the database resource in Lightsail."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the database."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code for the database. Include this code in your email to support when you have questions about a
    database in Lightsail. This code enables our support team to look up your Lightsail information more easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the database was created. Formatted in Unix time."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeRelationalDatabaseOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type for the database (for example, RelationalDatabase)."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    relational_database_blueprint_id: Optional[str] = Field(default=UNSET, alias="relationalDatabaseBlueprintId")
    """The blueprint ID for the database. A blueprint describes the major engine version of a database."""

    relational_database_bundle_id: Optional[str] = Field(default=UNSET, alias="relationalDatabaseBundleId")
    """The bundle ID for the database. A bundle describes the performance specifications for your database."""

    master_database_name: Optional[str] = Field(default=UNSET, alias="masterDatabaseName")
    """The name of the master database created when the Lightsail database resource is created."""

    hardware: Optional[RelationalDatabaseHardware] = UNSET
    state: Optional[str] = UNSET
    """Describes the current state of the database."""

    secondary_availability_zone: Optional[str] = Field(default=UNSET, alias="secondaryAvailabilityZone")
    """Describes the secondary Availability Zone of a high availability database. The secondary database is used for
    failover support of a high availability database."""

    backup_retention_enabled: Optional[bool] = Field(default=UNSET, alias="backupRetentionEnabled")
    """A Boolean value indicating whether automated backup retention is enabled for the database."""

    pending_modified_values: Optional[PendingModifiedRelationalDatabaseValues] = Field(
        default=UNSET, alias="pendingModifiedValues"
    )
    engine: Optional[str] = UNSET
    """The database software (for example, MySQL)."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The database engine version (for example, 5.7.23)."""

    latest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="latestRestorableTime")
    """The latest point in time to which the database can be restored. Formatted in Unix time."""

    master_username: Optional[str] = Field(default=UNSET, alias="masterUsername")
    """The master user name of the database."""

    parameter_apply_status: Optional[str] = Field(default=UNSET, alias="parameterApplyStatus")
    """The status of parameter updates for the database."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="preferredBackupWindow")
    """The daily time range during which automated backups are created for the database (for example, 16:00-16:30)."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur on the database. In the format
    ddd:hh24:mi-ddd:hh24:mi. For example, Tue:17:00-Tue:17:30."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="publiclyAccessible")
    """A Boolean value indicating whether the database is publicly accessible."""

    master_endpoint: Optional[RelationalDatabaseEndpoint] = Field(default=UNSET, alias="masterEndpoint")
    pending_maintenance_actions: Optional[list[PendingMaintenanceAction]] = Field(
        default=UNSET, alias="pendingMaintenanceActions"
    )
    """Describes the pending maintenance actions for the database."""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="caCertificateIdentifier")
    """The certificate associated with the database."""


class RelationalDatabaseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeRelationalDatabaseOrStr]
    tags: NotRequired[list[TagModelDict]]
    relational_database_blueprint_id: NotRequired[str]
    relational_database_bundle_id: NotRequired[str]
    master_database_name: NotRequired[str]
    hardware: NotRequired[RelationalDatabaseHardwareDict]
    state: NotRequired[str]
    secondary_availability_zone: NotRequired[str]
    backup_retention_enabled: NotRequired[bool]
    pending_modified_values: NotRequired[PendingModifiedRelationalDatabaseValuesDict]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    latest_restorable_time: NotRequired[RFC3339DateTime]
    master_username: NotRequired[str]
    parameter_apply_status: NotRequired[str]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    master_endpoint: NotRequired[RelationalDatabaseEndpointDict]
    pending_maintenance_actions: NotRequired[list[PendingMaintenanceActionDict]]
    ca_certificate_identifier: NotRequired[str]
