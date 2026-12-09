from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_entry import InstanceEntry, InstanceEntryDict


class CreateCloudFormationStackRequest(SdkBaseModel):
    instances: list[InstanceEntry]
    """An array of parameters that will be used to create the new Amazon EC2 instance. You can only pass one instance
    entry at a time in this array. You will get an invalid parameter error if you pass more than one instance entry in
    this array."""


class CreateCloudFormationStackRequestDict(TypedDict):
    instances: list[InstanceEntryDict]
