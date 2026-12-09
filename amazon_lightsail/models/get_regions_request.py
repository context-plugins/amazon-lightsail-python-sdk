from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRegionsRequest(SdkBaseModel):
    include_availability_zones: Optional[bool] = Field(default=UNSET, alias="includeAvailabilityZones")
    """A Boolean value indicating whether to also include Availability Zones in your get regions request. Availability
    Zones are indicated with a letter: us-east-2a."""

    include_relational_database_availability_zones: Optional[bool] = Field(
        default=UNSET, alias="includeRelationalDatabaseAvailabilityZones"
    )
    """A Boolean value indicating whether to also include Availability Zones for databases in your get regions request.
    Availability Zones are indicated with a letter (us-east-2a)."""


class GetRegionsRequestDict(TypedDict):
    include_availability_zones: NotRequired[bool]
    include_relational_database_availability_zones: NotRequired[bool]
