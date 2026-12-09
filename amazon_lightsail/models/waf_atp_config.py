from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payload_type import PayloadTypeOrStr
from .waf_response_inspection import WafResponseInspection, WafResponseInspectionDict


class WafAtpConfig(SdkBaseModel):
    login_path: Optional[str] = Field(default=UNSET, alias="loginPath")
    """The path of the login endpoint of your application (for example, /login). Login paths that start with the path
    that you specify are a match. Constraints: Must start with a forward slash (/). Must contain from 1 to 256
    characters."""

    payload_type: Optional[PayloadTypeOrStr] = Field(default=UNSET, alias="payloadType")
    """The content type of the request body of login requests. The following content types are possible: JSON – The
    request body is in JSON format. FORM_ENCODED – The request body is form encoded."""

    username_field: Optional[str] = Field(default=UNSET, alias="usernameField")
    """The name of the field in the request body that contains the username (for example, /username for JSON or username
    for FORM_ENCODED). Constraints: For a JSON payload, must be a JSON pointer that starts with a forward slash (/).
    Must contain from 1 to 512 characters."""

    password_field: Optional[str] = Field(default=UNSET, alias="passwordField")
    """The name of the field in the request body that contains the password (for example, /password for JSON or password
    for FORM_ENCODED). Constraints: For a JSON payload, must be a JSON pointer that starts with a forward slash (/).
    Must contain from 1 to 512 characters."""

    response_inspection: Optional[WafResponseInspection] = Field(default=UNSET, alias="responseInspection")


class WafAtpConfigDict(TypedDict):
    login_path: NotRequired[str]
    payload_type: NotRequired[PayloadTypeOrStr]
    username_field: NotRequired[str]
    password_field: NotRequired[str]
    response_inspection: NotRequired[WafResponseInspectionDict]
