from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfileType(str, Enum):
    """The type of the profile. The following profile types are possible: Lightsailor – The account is not enrolled in
    the Lightsail partner program. LightsailPartner – The account is enrolled in the Lightsail partner program."""

    LIGHTSAILOR = "Lightsailor"
    LIGHTSAIL_PARTNER = "LightsailPartner"

    __str__ = str.__str__


ProfileTypeOrStr: TypeAlias = Annotated[ProfileType | str, open_enum_validator(ProfileType)]
