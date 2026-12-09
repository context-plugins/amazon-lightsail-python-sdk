from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.app_category import AppCategoryOrStr
from .enums.platform import PlatformOrStr
from .enums.type import TypeOrStr


class Blueprint(SdkBaseModel):
    blueprint_id: Optional[str] = Field(default=UNSET, alias="blueprintId")
    """The ID for the virtual private server image (app_wordpress_x_x or app_lamp_x_x)."""

    name: Optional[str] = UNSET
    """The friendly name of the blueprint (Amazon Linux)."""

    group: Optional[str] = UNSET
    """The group name of the blueprint (amazon-linux)."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of the blueprint (os or app)."""

    description: Optional[str] = UNSET
    """The description of the blueprint."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value indicating whether the blueprint is active. Inactive blueprints are listed to support customers
    with existing instances but are not necessarily available for launch of new instances. Blueprints are marked
    inactive when they become outdated due to operating system updates or new application releases."""

    min_power: Optional[int] = Field(default=UNSET, alias="minPower")
    """The minimum bundle power required to run this blueprint. For example, you need a bundle with a power value of 500
    or more to create an instance that uses a blueprint with a minimum power value of 500. 0 indicates that the
    blueprint runs on all instance sizes."""

    version: Optional[str] = UNSET
    """The version number of the operating system, application, or stack ( 2016.03.0)."""

    version_code: Optional[str] = Field(default=UNSET, alias="versionCode")
    """The version code."""

    product_url: Optional[str] = Field(default=UNSET, alias="productUrl")
    """The product URL to learn more about the image or blueprint."""

    license_url: Optional[str] = Field(default=UNSET, alias="licenseUrl")
    """The end-user license agreement URL for the image or blueprint."""

    platform: Optional[PlatformOrStr] = UNSET
    """The operating system platform (either Linux/Unix-based or Windows Server-based) of the blueprint."""

    app_category: Optional[AppCategoryOrStr] = Field(default=UNSET, alias="appCategory")
    """Virtual computer blueprints that are supported by Lightsail for Research. This parameter only applies to
    Lightsail for Research resources."""


class BlueprintDict(TypedDict):
    blueprint_id: NotRequired[str]
    name: NotRequired[str]
    group: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    description: NotRequired[str]
    is_active: NotRequired[bool]
    min_power: NotRequired[int]
    version: NotRequired[str]
    version_code: NotRequired[str]
    product_url: NotRequired[str]
    license_url: NotRequired[str]
    platform: NotRequired[PlatformOrStr]
    app_category: NotRequired[AppCategoryOrStr]
