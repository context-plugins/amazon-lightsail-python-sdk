from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain import Domain, DomainDict


class GetDomainResult(SdkBaseModel):
    domain: Optional[Domain] = UNSET


class GetDomainResultDict(TypedDict):
    domain: NotRequired[DomainDict]
