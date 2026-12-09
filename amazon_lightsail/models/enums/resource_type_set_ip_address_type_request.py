from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeSetIpAddressTypeRequest(str, Enum):
    """The resource type. The resource values are Distribution, Instance, and LoadBalancer. Distribution-related APIs
    are available only in the N. Virginia (us-east-1) Amazon Web Services Region. Set your Amazon Web Services Region
    configuration to us-east-1 to create, view, or edit distributions."""

    CONTAINER_SERVICE = "ContainerService"
    INSTANCE = "Instance"
    STATIC_IP = "StaticIp"
    KEY_PAIR = "KeyPair"
    INSTANCE_SNAPSHOT = "InstanceSnapshot"
    DOMAIN = "Domain"
    PEERED_VPC = "PeeredVpc"
    LOAD_BALANCER = "LoadBalancer"
    LOAD_BALANCER_TLS_CERTIFICATE = "LoadBalancerTlsCertificate"
    DISK = "Disk"
    DISK_SNAPSHOT = "DiskSnapshot"
    RELATIONAL_DATABASE = "RelationalDatabase"
    RELATIONAL_DATABASE_SNAPSHOT = "RelationalDatabaseSnapshot"
    EXPORT_SNAPSHOT_RECORD = "ExportSnapshotRecord"
    CLOUD_FORMATION_STACK_RECORD = "CloudFormationStackRecord"
    ALARM = "Alarm"
    CONTACT_METHOD = "ContactMethod"
    DISTRIBUTION = "Distribution"
    CERTIFICATE = "Certificate"
    BUCKET = "Bucket"

    __str__ = str.__str__


ResourceTypeSetIpAddressTypeRequestOrStr: TypeAlias = Annotated[
    ResourceTypeSetIpAddressTypeRequest | str, open_enum_validator(ResourceTypeSetIpAddressTypeRequest)
]
