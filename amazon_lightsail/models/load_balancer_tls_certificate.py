from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.failure_reason import FailureReasonOrStr
from .enums.resource_type_load_balancer_tls_certificate import ResourceTypeLoadBalancerTlsCertificateOrStr
from .enums.revocation_reason import RevocationReasonOrStr
from .enums.status_load_balancer_tls_certificate import StatusLoadBalancerTlsCertificateOrStr
from .load_balancer_tls_certificate_domain_validation_record import (
    LoadBalancerTlsCertificateDomainValidationRecord,
    LoadBalancerTlsCertificateDomainValidationRecordDict,
)
from .load_balancer_tls_certificate_renewal_summary import (
    LoadBalancerTlsCertificateRenewalSummary,
    LoadBalancerTlsCertificateRenewalSummaryDict,
)
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class LoadBalancerTlsCertificate(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the SSL/TLS certificate (my-certificate)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the SSL/TLS certificate."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail load
    balancer or SSL/TLS certificate. This code enables our support team to look up your Lightsail information more
    easily."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when you created your SSL/TLS certificate."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeLoadBalancerTlsCertificateOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type (LoadBalancerTlsCertificate). Instance - A Lightsail instance (a virtual private server)
    StaticIp - A static IP address KeyPair - The key pair used to connect to a Lightsail instance InstanceSnapshot - A
    Lightsail instance snapshot Domain - A DNS zone PeeredVpc - A peered VPC LoadBalancer - A Lightsail load balancer
    LoadBalancerTlsCertificate - An SSL/TLS certificate associated with a Lightsail load balancer Disk - A Lightsail
    block storage disk DiskSnapshot - A block storage disk snapshot"""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    load_balancer_name: Optional[str] = Field(default=UNSET, alias="loadBalancerName")
    """The load balancer name where your SSL/TLS certificate is attached."""

    is_attached: Optional[bool] = Field(default=UNSET, alias="isAttached")
    """When true, the SSL/TLS certificate is attached to the Lightsail load balancer."""

    status: Optional[StatusLoadBalancerTlsCertificateOrStr] = UNSET
    """The validation status of the SSL/TLS certificate. Valid values are below."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name for your SSL/TLS certificate."""

    domain_validation_records: Optional[list[LoadBalancerTlsCertificateDomainValidationRecord]] = Field(
        default=UNSET, alias="domainValidationRecords"
    )
    """An array of LoadBalancerTlsCertificateDomainValidationRecord objects describing the records."""

    failure_reason: Optional[FailureReasonOrStr] = Field(default=UNSET, alias="failureReason")
    """The validation failure reason, if any, of the certificate. The following failure reasons are possible:
    NO_AVAILABLE_CONTACTS - This failure applies to email validation, which is not available for Lightsail certificates.
    ADDITIONAL_VERIFICATION_REQUIRED - Lightsail requires additional information to process this certificate request.
    This can happen as a fraud-protection measure, such as when the domain ranks within the Alexa top 1000 websites. To
    provide the required information, use the AWS Support Center to contact AWS Support. You cannot request a
    certificate for Amazon-owned domain names su"""

    issued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="issuedAt")
    """The time when the SSL/TLS certificate was issued."""

    issuer: Optional[str] = UNSET
    """The issuer of the certificate."""

    key_algorithm: Optional[str] = Field(default=UNSET, alias="keyAlgorithm")
    """The algorithm used to generate the key pair (the public and private key)."""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notAfter")
    """The timestamp when the SSL/TLS certificate expires."""

    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notBefore")
    """The timestamp when the SSL/TLS certificate is first valid."""

    renewal_summary: Optional[LoadBalancerTlsCertificateRenewalSummary] = Field(default=UNSET, alias="renewalSummary")
    revocation_reason: Optional[RevocationReasonOrStr] = Field(default=UNSET, alias="revocationReason")
    """The reason the certificate was revoked. This value is present only when the certificate status is REVOKED."""

    revoked_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="revokedAt")
    """The timestamp when the certificate was revoked. This value is present only when the certificate status is
    REVOKED."""

    serial: Optional[str] = UNSET
    """The serial number of the certificate."""

    signature_algorithm: Optional[str] = Field(default=UNSET, alias="signatureAlgorithm")
    """The algorithm that was used to sign the certificate."""

    subject: Optional[str] = UNSET
    """The name of the entity that is associated with the public key contained in the certificate."""

    subject_alternative_names: Optional[list[str]] = Field(default=UNSET, alias="subjectAlternativeNames")
    """An array of strings that specify the alternate domains (example2.com) and subdomains (blog.example.com) for the
    certificate."""


class LoadBalancerTlsCertificateDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    support_code: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeLoadBalancerTlsCertificateOrStr]
    tags: NotRequired[list[TagModelDict]]
    load_balancer_name: NotRequired[str]
    is_attached: NotRequired[bool]
    status: NotRequired[StatusLoadBalancerTlsCertificateOrStr]
    domain_name: NotRequired[str]
    domain_validation_records: NotRequired[list[LoadBalancerTlsCertificateDomainValidationRecordDict]]
    failure_reason: NotRequired[FailureReasonOrStr]
    issued_at: NotRequired[RFC3339DateTime]
    issuer: NotRequired[str]
    key_algorithm: NotRequired[str]
    not_after: NotRequired[RFC3339DateTime]
    not_before: NotRequired[RFC3339DateTime]
    renewal_summary: NotRequired[LoadBalancerTlsCertificateRenewalSummaryDict]
    revocation_reason: NotRequired[RevocationReasonOrStr]
    revoked_at: NotRequired[RFC3339DateTime]
    serial: NotRequired[str]
    signature_algorithm: NotRequired[str]
    subject: NotRequired[str]
    subject_alternative_names: NotRequired[list[str]]
