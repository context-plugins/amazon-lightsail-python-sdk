from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_method import ContactMethod, ContactMethodDict


class GetContactMethodsResult(SdkBaseModel):
    contact_methods: Optional[list[ContactMethod]] = Field(default=UNSET, alias="contactMethods")
    """An array of objects that describe the contact methods."""


class GetContactMethodsResultDict(TypedDict):
    contact_methods: NotRequired[list[ContactMethodDict]]
