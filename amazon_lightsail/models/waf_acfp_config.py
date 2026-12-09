from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payload_type_waf_acfp_config import PayloadTypeWafAcfpConfigOrStr
from .waf_response_inspection import WafResponseInspection, WafResponseInspectionDict


class WafAcfpConfig(SdkBaseModel):
    payload_type: Optional[PayloadTypeWafAcfpConfigOrStr] = Field(default=UNSET, alias="payloadType")
    """The content type of the request body of account creation requests. The following content types are possible: JSON
    – The request body is in JSON format. FORM_ENCODED – The request body is form encoded."""

    creation_path: Optional[str] = Field(default=UNSET, alias="creationPath")
    """The path of the endpoint that accepts completed account creation forms (for example, /signup/submit). This
    endpoint must accept POST requests. Constraints: Must start with a forward slash (/). Must contain from 1 to 256
    characters."""

    registration_page_path: Optional[str] = Field(default=UNSET, alias="registrationPagePath")
    """The path of the page that displays the account creation form (for example, /signup). Constraints: Must start with
    a forward slash (/). Must contain from 1 to 256 characters."""

    response_inspection: Optional[WafResponseInspection] = Field(default=UNSET, alias="responseInspection")


class WafAcfpConfigDict(TypedDict):
    payload_type: NotRequired[PayloadTypeWafAcfpConfigOrStr]
    creation_path: NotRequired[str]
    registration_page_path: NotRequired[str]
    response_inspection: NotRequired[WafResponseInspectionDict]
