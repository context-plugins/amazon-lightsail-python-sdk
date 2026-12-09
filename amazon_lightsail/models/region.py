from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict
from .enums.name_amazon_lightsail_regions_api import NameAmazonLightsailRegionsApiOrStr


class Region(SdkBaseModel):
    continent_code: Optional[str] = Field(default=UNSET, alias="continentCode")
    """The continent code (NA, meaning North America)."""

    description: Optional[str] = UNSET
    """The description of the Amazon Web Services Region (This region is recommended to serve users in the eastern
    United States and eastern Canada)."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name (Ohio)."""

    name: Optional[NameAmazonLightsailRegionsApiOrStr] = UNSET
    """The region name (us-east-2)."""

    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="availabilityZones")
    """The Availability Zones. Follows the format us-east-2a (case-sensitive)."""

    relational_database_availability_zones: Optional[list[AvailabilityZone]] = Field(
        default=UNSET, alias="relationalDatabaseAvailabilityZones"
    )
    """The Availability Zones for databases. Follows the format us-east-2a (case-sensitive)."""


class RegionDict(TypedDict):
    continent_code: NotRequired[str]
    description: NotRequired[str]
    display_name: NotRequired[str]
    name: NotRequired[NameAmazonLightsailRegionsApiOrStr]
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
    relational_database_availability_zones: NotRequired[list[AvailabilityZoneDict]]
