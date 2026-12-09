from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketCorsRule(SdkBaseModel):
    id: Optional[str] = UNSET
    """A unique identifier for the CORS rule. The ID value can be up to 255 characters long. The IDs help you find a
    rule in the configuration."""

    allowed_methods: list[str] = Field(alias="allowedMethods")
    """The HTTP methods that are allowed when accessing the bucket from the specified origin. Each CORS rule must
    identify at least one origin and one method. You can use the following HTTP methods: GET - Retrieves data from the
    server, such as downloading files or viewing content. PUT - Uploads or replaces data on the server, such as
    uploading new files. POST - Sends data to the server for processing, such as submitting forms or creating new
    resources. DELETE - Removes data from the server, such as deleting files or resources. HEAD - Retrieves only the
    headers from the server without the actual cont"""

    allowed_origins: list[str] = Field(alias="allowedOrigins")
    """One or more origins you want customers to be able to access the bucket from. Each CORS rule must identify at
    least one origin and one method."""

    allowed_headers: Optional[list[str]] = Field(default=UNSET, alias="allowedHeaders")
    """Headers that are specified in the Access-Control-Request-Headers header. These headers are allowed in a preflight
    OPTIONS request. In response to any preflight OPTIONS request, Amazon S3 returns any requested headers that are
    allowed."""

    expose_headers: Optional[list[str]] = Field(default=UNSET, alias="exposeHeaders")
    """One or more headers in the response that you want customers to be able to access from their applications (for
    example, from a JavaScript XMLHttpRequest object)."""

    max_age_seconds: Optional[int] = Field(default=UNSET, alias="maxAgeSeconds")
    """The time in seconds that your browser is to cache the preflight response for the specified resource. A CORS rule
    can have only one maxAgeSeconds element."""


class BucketCorsRuleDict(TypedDict):
    id: NotRequired[str]
    allowed_methods: list[str]
    allowed_origins: list[str]
    allowed_headers: NotRequired[list[str]]
    expose_headers: NotRequired[list[str]]
    max_age_seconds: NotRequired[int]
