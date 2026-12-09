from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateRelationalDatabaseFromSnapshotRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name to use for your new Lightsail database resource. Constraints: Must contain from 2 to 255 alphanumeric
    characters, or hyphens. The first and last character must be a letter or number."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone in which to create your new database. Use the us-east-2a case-sensitive format. You can get
    a list of Availability Zones by using the get regions operation. Be sure to add the include relational database
    Availability Zones parameter to your request."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="publiclyAccessible")
    """Specifies the accessibility options for your new database. A value of true specifies a database that is available
    to resources outside of your Lightsail account. A value of false specifies a database that is available only to your
    Lightsail resources in the same region as your database."""

    relational_database_snapshot_name: Optional[str] = Field(default=UNSET, alias="relationalDatabaseSnapshotName")
    """The name of the database snapshot from which to create your new database."""

    relational_database_bundle_id: Optional[str] = Field(default=UNSET, alias="relationalDatabaseBundleId")
    """The bundle ID for your new database. A bundle describes the performance specifications for your database. You can
    get a list of database bundle IDs by using the get relational database bundles operation. When creating a new
    database from a snapshot, you cannot choose a bundle that is smaller than the bundle of the source database."""

    source_relational_database_name: Optional[str] = Field(default=UNSET, alias="sourceRelationalDatabaseName")
    """The name of the source database."""

    restore_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="restoreTime")
    """The date and time to restore your database from. Constraints: Must be before the latest restorable time for the
    database. Cannot be specified if the use latest restorable time parameter is true. Specified in Coordinated
    Universal Time (UTC). Specified in the Unix time format. For example, if you wish to use a restore time of October
    1, 2018, at 8 PM UTC, then you input 1538424000 as the restore time."""

    use_latest_restorable_time: Optional[bool] = Field(default=UNSET, alias="useLatestRestorableTime")
    """Specifies whether your database is restored from the latest backup time. A value of true restores from the latest
    backup time. Default: false Constraints: Cannot be specified if the restore time parameter is provided."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateRelationalDatabaseFromSnapshotRequestDict(TypedDict):
    relational_database_name: str
    availability_zone: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    relational_database_snapshot_name: NotRequired[str]
    relational_database_bundle_id: NotRequired[str]
    source_relational_database_name: NotRequired[str]
    restore_time: NotRequired[RFC3339DateTime]
    use_latest_restorable_time: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
