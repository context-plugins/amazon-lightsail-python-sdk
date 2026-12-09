from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GetObject(str, Enum):
    """Specifies the anonymous access to all objects in a bucket. The following options can be specified: public - Sets
    all objects in the bucket to public (read-only), making them readable by anyone in the world. If the getObject value
    is set to public, then all objects in the bucket default to public regardless of the allowPublicOverrides value.
    private - Sets all objects in the bucket to private, making them readable only by you or anyone you give access to.
    If the getObject value is set to private, and the allowPublicOverrides value is set to true, then all objects in the
    bucket default to privat"""

    PUBLIC = "public"
    PRIVATE = "private"

    __str__ = str.__str__


GetObjectOrStr: TypeAlias = Annotated[GetObject | str, open_enum_validator(GetObject)]
