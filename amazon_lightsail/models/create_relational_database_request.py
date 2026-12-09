from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateRelationalDatabaseRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name to use for your new Lightsail database resource. Constraints: Must contain from 2 to 255 alphanumeric
    characters, or hyphens. The first and last character must be a letter or number."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone in which to create your new database. Use the us-east-2a case-sensitive format. You can get
    a list of Availability Zones by using the get regions operation. Be sure to add the include relational database
    Availability Zones parameter to your request."""

    relational_database_blueprint_id: str = Field(alias="relationalDatabaseBlueprintId")
    """The blueprint ID for your new database. A blueprint describes the major engine version of a database. You can get
    a list of database blueprints IDs by using the get relational database blueprints operation."""

    relational_database_bundle_id: str = Field(alias="relationalDatabaseBundleId")
    """The bundle ID for your new database. A bundle describes the performance specifications for your database. You can
    get a list of database bundle IDs by using the get relational database bundles operation."""

    master_database_name: str = Field(alias="masterDatabaseName")
    """The meaning of this parameter differs according to the database engine you use. MySQL The name of the database to
    create when the Lightsail database resource is created. If this parameter isn't specified, no database is created in
    the database resource. Constraints: Must contain 1 to 64 letters or numbers. Must begin with a letter. Subsequent
    characters can be letters, underscores, or digits (0- 9). Can't be a word reserved by the specified database engine.
    For more information about reserved words in MySQL, see the Keywords and Reserved Words articles for MySQL 5.6,
    MySQL 5.7, and MySQL 8.0."""

    master_username: str = Field(alias="masterUsername")
    """The name for the master user. MySQL Constraints: Required for MySQL. Must be 1 to 16 letters or numbers. Can
    contain underscores. First character must be a letter. Can't be a reserved word for the chosen database engine. For
    more information about reserved words in MySQL 5.6 or 5.7, see the Keywords and Reserved Words articles for MySQL
    5.6, MySQL 5.7, or MySQL 8.0. PostgreSQL Constraints: Required for PostgreSQL. Must be 1 to 63 letters or numbers.
    Can contain underscores. First character must be a letter. Can't be a reserved word for the chosen database engine.
    For more information about res"""

    master_user_password: Optional[str] = Field(default=UNSET, alias="masterUserPassword")
    """The password for the master user. The password can include any printable ASCII character except \"/\", \"\"\", or
    \"@\". It cannot contain spaces. MySQL Constraints: Must contain from 8 to 41 characters. PostgreSQL Constraints:
    Must contain from 8 to 128 characters."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="preferredBackupWindow")
    """The daily time range during which automated backups are created for your new database if automated backups are
    enabled. The default is a 30-minute window selected at random from an 8-hour block of time for each AWS Region. For
    more information about the preferred backup window time blocks for each region, see the Working With Backups guide
    in the Amazon Relational Database Service documentation. Constraints: Must be in the hh24:mi-hh24:mi format.
    Example: 16:00-16:30 Specified in Coordinated Universal Time (UTC). Must not conflict with the preferred maintenance
    window. Must be at least 30 minu"""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur on your new database. The default is a 30-minute
    window selected at random from an 8-hour block of time for each AWS Region, occurring on a random day of the week.
    Constraints: Must be in the ddd:hh24:mi-ddd:hh24:mi format. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun. Must be
    at least 30 minutes. Specified in Coordinated Universal Time (UTC). Example: Tue:17:00-Tue:17:30"""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="publiclyAccessible")
    """Specifies the accessibility options for your new database. A value of true specifies a database that is available
    to resources outside of your Lightsail account. A value of false specifies a database that is available only to your
    Lightsail resources in the same region as your database."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateRelationalDatabaseRequestDict(TypedDict):
    relational_database_name: str
    availability_zone: NotRequired[str]
    relational_database_blueprint_id: str
    relational_database_bundle_id: str
    master_database_name: str
    master_username: str
    master_user_password: NotRequired[str]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
