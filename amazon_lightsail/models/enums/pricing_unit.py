from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PricingUnit(str, Enum):
    """The unit of measurement that's used for the cost estimate."""

    GB = "GB"
    HRS = "Hrs"
    GB_MO = "GB-Mo"
    BUNDLES = "Bundles"
    QUERIES = "Queries"

    __str__ = str.__str__


PricingUnitOrStr: TypeAlias = Annotated[PricingUnit | str, open_enum_validator(PricingUnit)]
